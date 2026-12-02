"""check_pacing.py - compare a voiceover's pacing with the measured top-performer ranges.

Usage: python check_pacing.py vo_timing.json [--json]

Input is the vo_timing.json written by voiceover.py: [{text, start, end, words: [[word, s, e], ...]}, ...]
(a Whisper transcript converted to the same shape also works, one entry per sentence).

Reference ranges come from 11 million-view Roblox story Shorts measured at 30 fps / Whisper word times
(see references/evidence.md). They describe what those videos did; there is NO control group, so a value
outside the range is a prompt to look, not proof of a problem. Word times are good to about +-0.1 s.
"""
import json, re, statistics, sys

REF = {  # metric: (low, high, note)
    "duration_s":            (29.8, 64.2, "11 videos, median 55 s"),
    "words":                 (136, 294, "median 224"),
    "wpm":                   (216, 275, "speech span only; median 260; skill default (~145 wpm) is far below"),
    "words_per_sentence":    (5, 12, "median of per-video medians"),
    "median_sentence_gap_s": (0.15, 0.32, "skill default adds 0.30 + 0.12 = 0.42"),
    "dead_air_pct":          (1.7, 19.2, "share of runtime in gaps > 0.25 s; median 7.9"),
    "first_sentence_end_s":  (1.2, 4.3, "premise stated by then in 11/11; median 2.5"),
    "tail_after_last_word_s": (0.0, 1.3, "median 0.1 s: videos stop almost on the last word"),
}


def metrics(lines):
    words = [w for l in lines for w in l["words"]]
    dur_voice = lines[-1]["end"]
    span = words[-1][2] - words[0][1]
    gaps = [words[i][1] - words[i - 1][2] for i in range(1, len(words))]
    sent_gaps = [words[i][1] - words[i - 1][2] for i in range(1, len(words)) if re.search(r"[.!?]$", words[i - 1][0])]
    sent, c = [], 0
    for w in words:
        c += 1
        if re.search(r"[.!?]$", w[0]):
            sent.append(c); c = 0
    if c: sent.append(c)
    big = [g for g in gaps if g > 0.25]
    first_end = next((words[i][2] for i in range(len(words)) if re.search(r"[.!?]$", words[i][0])), words[-1][2])
    return {
        "duration_s": round(dur_voice, 1), "words": len(words),
        "wpm": round(len(words) / span * 60, 1),
        "words_per_sentence": statistics.median(sent),
        "median_sentence_gap_s": round(statistics.median(sent_gaps), 2) if sent_gaps else None,
        "dead_air_pct": round(sum(big) / dur_voice * 100, 1),
        "first_sentence_end_s": round(first_end, 1),
        "tail_after_last_word_s": 0.0,  # set by the cinematic's END_T; voice file itself ends on the last word
        "suggested_shots": f"{int(dur_voice * 0.69)}-{int(dur_voice * 1.32)} (6.9-13.2 cuts per 10 s)",
        "first_shot_len_s": "<= 1.3 s (10 of 11 references; median 0.77 s)",
    }


def main():
    lines = json.load(open(sys.argv[1], encoding="utf-8"))
    m = metrics(lines)
    if "--json" in sys.argv:
        print(json.dumps(m, indent=1)); return
    print(f"{'metric':26s} {'yours':>10s}   reference range")
    for k, v in m.items():
        if k in REF:
            lo, hi, note = REF[k]
            flag = "" if v is None or lo <= v <= hi else "   <-- outside"
            print(f"{k:26s} {str(v):>10s}   {lo}-{hi}  ({note}){flag}")
        else:
            print(f"{k:26s} {str(v):>10s}")


if __name__ == "__main__":
    main()
