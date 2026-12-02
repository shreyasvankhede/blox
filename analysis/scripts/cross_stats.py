"""Cross-video stats from out/vNN/summary.json (+frames.csv). usage: cross_stats.py ids... """
import json, sys, subprocess, numpy as np, wave, os
idx = dict(l.rstrip("\n").split("\t") for l in open("out/index.txt"))
def audio_db(n):
    p = "/tmp/_a.wav"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i","/home/user/blox/Reference videos/"+idx[n],"-ac","1","-ar","16000",p],check=True)
    with wave.open(p) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    h = 16000//30; k = len(x)//h
    return 20*np.log10(np.sqrt((x[:k*h].reshape(k,h)**2).mean(1)+1e-12))
print("id   dur  cuts  c/10s  [0-10s] [10-30] [30-end] wpm  words/shot  cuts_on_word(±.12s)  chance  dB_speech dB_gap  gapN")
for n in sys.argv[1:]:
    s = json.load(open(f"out/{n}/summary.json")); w = s["audio"]["words"]; c = np.array(s["cut_times_s"]); d = s["dur_s"]
    on = np.array([x[1] for x in w])
    near = np.mean([np.min(np.abs(on - t)) <= 0.12 for t in c]) if len(c) else 0
    # chance: fraction of random times within .12 of a word onset
    rng = np.random.default_rng(0); r = rng.uniform(0, d, 5000); chance = np.mean([np.min(np.abs(on - t)) <= 0.12 for t in r])
    seg = lambda a, b: round(((c >= a) & (c < b)).sum() / max(min(b, d) - a, 1e-6) * 10, 1)
    db = audio_db(n); tt = np.arange(len(db))/30
    sp = np.zeros(len(db), bool)
    for _, a, b in w: sp[int(a*30):int(b*30)+1] = True
    gaps = []
    for i in range(1, len(w)):
        a, b = w[i-1][2], w[i][1]
        if b - a > 0.35: gaps.append(db[int((a+0.1)*30):int((b-0.05)*30)].mean())
    print(n, f"{d:5.1f} {s['n_cuts']:4d} {s['cuts_per_10s']:6.1f}  {seg(0,10):6} {seg(10,30):6} {seg(30,d):7} {s['audio']['wpm']:6} {len(w)/(s['n_cuts']+1):5.2f}  {near:6.2f}  {chance:6.2f}   {db[sp].mean():6.1f} {np.mean(gaps) if gaps else float('nan'):6.1f} {len(gaps)}")
