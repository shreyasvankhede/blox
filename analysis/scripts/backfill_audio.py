"""Re-run audio/Whisper stage for any vNN whose summary.json has no words."""
import glob, importlib.util, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "..", "out")
spec = importlib.util.spec_from_file_location("av", os.path.join(here, "analyze_video.py"))
av = importlib.util.module_from_spec(spec); spec.loader.exec_module(av)
idx = dict(l.rstrip("\n").split("\t") for l in open(os.path.join(out, "index.txt")))
for d in sorted(glob.glob(out + "/v??")):
    n = os.path.basename(d); p = os.path.join(d, "summary.json")
    if not os.path.exists(p): continue
    s = json.load(open(p))
    if s["audio"].get("words"): continue
    s["audio"] = av.audio_stats(os.path.join("/home/user/blox/Reference videos", idx[n]), d, "small.en")
    json.dump(s, open(p, "w"), indent=1, ensure_ascii=False); print(n, s["audio"].get("n_words"), s["audio"].get("whisper_error"))
