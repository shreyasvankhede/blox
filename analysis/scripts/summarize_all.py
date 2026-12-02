"""summarize_all.py - one consistent metrics table for every analysed video (reads out/vNN/summary.json + frames.csv).
usage: python3 -I summarize_all.py OUTDIR  -> prints markdown table and writes OUTDIR/metrics.json"""
import csv, json, re, sys, numpy as np
out = sys.argv[1]
idx = dict(l.rstrip("\n").split("\t") for l in open(f"{out}/index.txt"))
res = {}
for n in sorted(idx):
    s = json.load(open(f"{out}/{n}/summary.json")); w = s["audio"]["words"]; d = s["dur_s"]
    cuts = np.array(s["cut_times_s"]); cf = s["cut_frames"]; L = np.array(s["shot_len_s"])
    c0 = np.append(cuts, 0.0)
    seg = lambda a, b: round(((cuts >= a) & (cuts < b)).sum() / max(min(b, d) - a, 1e-6) * 10, 1)
    starts = [w[0][1]] + [w[i][1] for i in range(1, len(w)) if re.search(r"[.!?]$", w[i-1][0])]
    starts = [t for t in starts if t > 0.3]
    rng = np.random.default_rng(1); r = rng.uniform(0.3, d, 4000)
    hit = lambda t, tol: bool(np.min(np.abs(c0 - t)) <= tol)
    off = [c0[np.argmin(np.abs(c0 - t))] - t for t in starts]
    f = np.array([float(x["flow"]) for x in csv.DictReader(open(f"{out}/{n}/frames.csv"))]); st = [0] + cf + [len(f)]
    mv = float(np.mean([np.median(f[a+2:b]) > 0.5 for a, b in zip(st[:-1], st[1:]) if b - a > 4]))
    g = [w[i][1] - w[i-1][2] for i in range(1, len(w))]
    sg = [w[i][1] - w[i-1][2] for i in range(1, len(w)) if re.search(r"[.!?]$", w[i-1][0])]
    first_end = next(w[i][2] for i in range(len(w)) if re.search(r"[.!?]$", w[i][0]))
    nsent = len(starts) + 1
    res[n] = dict(title=idx[n], dur=d, words=len(w), wpm=s["audio"]["wpm"], cuts=len(cuts), cuts10=round(len(cuts)/d*10, 2),
        seg0=seg(0, 10), seg1=seg(10, 30), seg2=seg(30, d), med_shot=round(float(np.median(L)), 2), p10=round(float(np.percentile(L, 10)), 2),
        p90=round(float(np.percentile(L, 90)), 2), first_shot=round(float(L[0]), 2), shots_per_sentence=round((len(cuts)+1)/nsent, 2),
        hit02=round(float(np.mean([hit(t, .2) for t in starts])), 2), chance02=round(float(np.mean([hit(t, .2) for t in r])), 2),
        offset=round(float(np.median(off)), 2), n_sent=len(starts), moving=round(mv, 2), gap=round(float(np.median(sg)), 2),
        dead=round(sum(x for x in g if x > .25)/d*100, 1), first_end=round(first_end, 1), tail=round(d - w[-1][2], 1))
json.dump(res, open(f"{out}/metrics.json", "w"), indent=1)
print("| id | dur | words | wpm | cuts | /10s | 0-10 | 10-30 | 30+ | med shot | first | shots/sent | sent-start hit (chance) | cut-vs-word | moving shots | gap | dead% | 1st sent ends | tail |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n, m in res.items():
    print(f"| {n} | {m['dur']:.1f} | {m['words']} | {m['wpm']:.0f} | {m['cuts']} | {m['cuts10']} | {m['seg0']} | {m['seg1']} | {m['seg2']} | {m['med_shot']} | {m['first_shot']} | {m['shots_per_sentence']} | {m['hit02']:.2f} ({m['chance02']:.2f}) | {m['offset']:+.2f} | {m['moving']:.2f} | {m['gap']} | {m['dead']} | {m['first_end']} | {m['tail']} |")
open_ = [m for k, m in res.items() if k not in ("v07", "v10")]
print("\nopen-9 medians:", {k: round(float(np.median([m[k] for m in open_])), 2) for k in ("dur","words","wpm","cuts10","med_shot","first_shot","shots_per_sentence","gap","dead","first_end","tail")})
print("open-9 ranges:", {k: (min(m[k] for m in open_), max(m[k] for m in open_)) for k in ("dur","words","wpm","cuts10","med_shot","first_shot","shots_per_sentence","hit02","moving","gap","dead","first_end","tail")})
