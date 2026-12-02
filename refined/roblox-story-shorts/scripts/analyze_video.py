"""analyze_video.py - frame-exact (30 fps, every frame) analysis of a vertical story video.

Usage: python3 -I analyze_video.py VIDEO OUTDIR [--whisper-model base.en]

Writes to OUTDIR:
  frames.csv      one row per 30fps frame: frame,t,luma,sat,d_pix,d_hist,flow,is_cut
  summary.json    cuts, shot lengths, hook stats, audio stats, words, pauses
  sheet_cuts.png  first frame of every shot (verify cut list against this)
  sheet_hook.png  first 3 s, a frame every 0.25 s
  sheet_all.png   a frame every 2 s (overview)
Cut rule: d_hist >= 0.38  OR  (d_pix >= 22 AND d_pix >= 3.5x median of previous 12 frames AND flow-independent).
Camera moves in Roblox are continuous, so d_pix alone over-fires; d_hist and the spike ratio are what separate cuts.
Frames are decoded through ffmpeg with fps=30 (24/60 fps sources are resampled; 24fps sources therefore
contain a duplicate frame every 5th frame, which is ignored for cut detection).
"""
import argparse, csv, json, os, subprocess, sys
import numpy as np
import cv2

FPS = 30
CORR_MAX = 0.65  # structural correlation between consecutive frames must fall below this for a cut
W, H = 135, 240


def decode(path):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}:flags=area", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def hist3(rgb):
    q = (rgb // 32).astype(np.int32)
    idx = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
    h = np.bincount(idx.ravel(), minlength=512).astype(np.float32)
    return h / h.sum()


def analyze_frames(path):
    rows, prev_g, prev_h, prev_small, prev_z = [], None, None, None, None
    for i, f in enumerate(decode(path)):
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
        hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV)
        h = hist3(f)
        small = cv2.resize(g, (68, 120), interpolation=cv2.INTER_AREA)
        zt = cv2.resize(g, (24, 42), interpolation=cv2.INTER_AREA).astype(np.float32)
        z = (zt - zt.mean()) / (zt.std() + 1e-6)
        if prev_g is None:
            d_pix = d_hist = flow = 0.0; corr = 1.0
        else:
            d_pix = float(np.abs(g.astype(np.int16) - prev_g.astype(np.int16)).mean())
            d_hist = float(0.5 * np.abs(h - prev_h).sum())
            corr = float((z * prev_z).mean())
            fl = cv2.calcOpticalFlowFarneback(prev_small, small, None, 0.5, 2, 15, 2, 5, 1.1, 0)
            flow = float(np.sqrt((fl ** 2).sum(-1)).mean())
        rows.append([i, round(i / FPS, 4), float(g.mean()), float(hsv[..., 1].mean()), d_pix, d_hist, flow, corr])
        prev_g, prev_h, prev_small, prev_z = g, h, small, z
    return rows


def detect_cuts(rows):
    d_pix = np.array([r[4] for r in rows]); d_hist = np.array([r[5] for r in rows]); corr = np.array([r[7] for r in rows])
    cuts = []
    for i in range(2, len(rows)):
        med = np.median(d_pix[max(0, i - 12):i]) if i > 1 else 0
        spike = d_pix[i] >= 22 and d_pix[i] >= 3.5 * max(med, 1.0)
        # strobing party/flash lights change colour but not structure; a real cut also drops the structural correlation
        if (d_hist[i] >= 0.38 or spike) and corr[i] < CORR_MAX:
            if not cuts or i - cuts[-1] > 4:
                cuts.append(i)
            elif d_pix[i] > d_pix[cuts[-1]]:
                cuts[-1] = i
    return cuts


def audio_stats(path, outdir, model_name):
    wav = os.path.join(outdir, "audio16k.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", "16000", wav], check=True)
    import wave
    with wave.open(wav) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS
    n = len(x) // hop
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    out = {"dur": len(x) / 16000, "rms_db_mean": float(db.mean()), "rms_db_p10": float(np.percentile(db, 10)),
           "rms_db_p90": float(np.percentile(db, 90)), "quiet_frac_below_-45dB": float((db < -45).mean())}
    words = []
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel(model_name, device="cpu", compute_type="int8")
        segs, _ = m.transcribe(x, language="en", word_timestamps=True, vad_filter=False)
        for s in segs:
            for wd in s.words:
                words.append([wd.word.strip(), round(wd.start, 2), round(wd.end, 2)])
        out["whisper"] = model_name
    except Exception as e:  # model download may be blocked
        out["whisper_error"] = repr(e)[:200]
    out["words"] = words
    if words:
        gaps = [(words[i][1] - words[i - 1][2]) for i in range(1, len(words))]
        out["first_word_t"] = words[0][1]
        out["last_word_end"] = words[-1][2]
        span = words[-1][2] - words[0][1]
        out["n_words"] = len(words)
        out["wpm"] = round(len(words) / span * 60, 1) if span > 0 else None
        out["pauses_gt_0.4s"] = [[round(words[i - 1][2], 2), round(g, 2)] for i, g in enumerate(gaps, 1) if g > 0.4]
    os.remove(wav)
    return out


def grab(path, t, w=270):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", path, "-frames:v", "1", "-vf", f"scale={w}:-2",
           "-f", "image2pipe", "-vcodec", "png", "-"]
    b = subprocess.run(cmd, capture_output=True).stdout
    if not b:
        return None
    return cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_COLOR)


def sheet(path, times, out, cols, labels=True):
    ims = []
    for t in times:
        im = grab(path, t)
        if im is None:
            im = np.zeros((480, 270, 3), np.uint8)
        if labels:
            cv2.putText(im, f"{t:.2f}s", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4)
            cv2.putText(im, f"{t:.2f}s", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 1)
        ims.append(im)
    hh, ww = ims[0].shape[:2]
    rows = (len(ims) + cols - 1) // cols
    canvas = np.zeros((rows * hh, cols * ww, 3), np.uint8)
    for k, im in enumerate(ims):
        im = cv2.resize(im, (ww, hh))
        canvas[(k // cols) * hh:(k // cols + 1) * hh, (k % cols) * ww:(k % cols + 1) * ww] = im
    cv2.imwrite(out, canvas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("outdir"); ap.add_argument("--whisper-model", default="base.en"); ap.add_argument("--reuse-audio", help="summary.json whose audio block to reuse")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    rows = analyze_frames(a.video)
    cuts = detect_cuts(rows)
    cutset = set(cuts)
    with open(os.path.join(a.outdir, "frames.csv"), "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["frame", "t", "luma", "sat", "d_pix", "d_hist", "flow", "corr", "is_cut"])
        for r in rows:
            wr.writerow([r[0], r[1], round(r[2], 2), round(r[3], 2), round(r[4], 3), round(r[5], 4), round(r[6], 3), round(r[7], 3),
                         int(r[0] in cutset)])
    dur = len(rows) / FPS
    starts = [0] + cuts
    lens = [((starts[i + 1] if i + 1 < len(starts) else len(rows)) - starts[i]) / FPS for i in range(len(starts))]
    flows = np.array([r[6] for r in rows]); luma = np.array([r[2] for r in rows])
    hook = [c / FPS for c in cuts if c / FPS <= 3.0]
    s = {"video": os.path.basename(a.video), "frames": len(rows), "dur_s": round(dur, 3),
         "n_cuts": len(cuts), "cut_times_s": [round(c / FPS, 3) for c in cuts], "cut_frames": cuts,
         "shot_len_s": [round(l, 2) for l in lens],
         "cuts_per_10s": round(len(cuts) / dur * 10, 2),
         "median_shot_s": round(float(np.median(lens)), 2), "mean_shot_s": round(float(np.mean(lens)), 2),
         "first_shot_s": round(lens[0], 2), "cuts_in_first_3s": len(hook),
         "cut_times_first_3s": [round(h, 2) for h in hook],
         "camera_flow_mean_px": round(float(flows.mean()), 3),
         "frac_frames_flow_gt_0.5px": round(float((flows > 0.5).mean()), 3),
         "frac_frames_static_flow_lt_0.15": round(float((flows < 0.15).mean()), 3),
         "luma_first_frame": round(float(luma[0]), 1), "luma_last_frame": round(float(luma[-1]), 1),
         "fade_from_black_start": bool(luma[0] < 20), "fade_to_black_end": bool(luma[-1] < 20),
         "audio": (json.load(open(a.reuse_audio))["audio"] if a.reuse_audio else audio_stats(a.video, a.outdir, a.whisper_model))}
    json.dump(s, open(os.path.join(a.outdir, "summary.json"), "w"), indent=1, ensure_ascii=False)
    sheet(a.video, [i / 4 for i in range(12)], os.path.join(a.outdir, "sheet_hook.png"), 6)
    ct = [min(c / FPS + 0.07, dur - 0.05) for c in starts]
    sheet(a.video, ct[:60], os.path.join(a.outdir, "sheet_cuts.png"), 10)
    sheet(a.video, [min(2 * i + 0.5, dur - 0.05) for i in range(int(dur / 2) + 1)], os.path.join(a.outdir, "sheet_all.png"), 8)
    print(f"{s['video'][:50]:50s} dur={dur:.1f}s cuts={len(cuts)} med_shot={s['median_shot_s']}s "
          f"wpm={s['audio'].get('wpm')}")


if __name__ == "__main__":
    main()
