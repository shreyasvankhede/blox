import glob, os, subprocess, sys, shutil
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "..", "out")
V = "/home/user/blox/Reference videos"
idx = dict(l.rstrip("\n").split("\t") for l in open(os.path.join(out, "index.txt")))
for n, f in sorted(idx.items()):
    old = os.path.join(here, "..", "out_v1_colorhist", n, "summary.json")
    subprocess.run([sys.executable, "-I", os.path.join(here, "analyze_video.py"), os.path.join(V, f), os.path.join(out, n), "--reuse-audio", old], stdin=subprocess.DEVNULL)
