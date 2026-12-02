import glob, os, subprocess, sys
V = "/home/user/blox/Reference videos"
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "..", "out")
vids = sorted(glob.glob(V + "/*.mp4"))
model = sys.argv[1] if len(sys.argv) > 1 else "small.en"
with open(os.path.join(out, "index.txt"), "w") as f:
    for i, v in enumerate(vids, 1):
        f.write(f"v{i:02d}\t{os.path.basename(v)}\n")
for i, v in enumerate(vids, 1):
    subprocess.run([sys.executable, "-I", os.path.join(here, "analyze_video.py"), v, os.path.join(out, f"v{i:02d}"),
                    "--whisper-model", model], stdin=subprocess.DEVNULL)
