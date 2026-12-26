"""Evidence for checking cuts on an EXPORTED video: every frame around each join, next to its sound level.
usage: python3 joins.py <video> <outdir> <fps> <cut second> [<cut second> ...]
Writes one frame sheet per join, levels.txt (dBFS per frame, * = the join) and silences.txt (every gap >= 0.25 s)."""
import array, math, os, subprocess, sys, tempfile, wave
from concurrent.futures import ThreadPoolExecutor

video, out, fps, cuts = sys.argv[1], sys.argv[2], float(sys.argv[3]), [float(c) for c in sys.argv[4:]]
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as tmp:
    wav = os.path.join(tmp, "a.wav")
    subprocess.run(["/usr/bin/afconvert", "-f", "WAVE", "-d", "LEI16@16000", "-c", "1", video, wav], check=True)
    with wave.open(wav) as w:
        rate, pcm = w.getframerate(), array.array("h", w.readframes(w.getnframes()))
total = len(pcm) / rate


def level(start, length):
    part = pcm[max(0, int(start * rate)):int((start + length) * rate)]
    rms = math.sqrt(sum(x * x for x in part) / len(part)) if part else 0
    return 20 * math.log10(max(rms, 1) / 32768)


half = round(0.5 * fps)
jobs = []
with open(os.path.join(out, "levels.txt"), "w") as f:
    for n, cut in enumerate(cuts, 1):
        frame = round(cut * fps)
        frames = [i for i in range(frame - half, frame + half + 1) if 0 <= i / fps < total]
        # sample mid-frame so rounding never shows the neighbour
        times = [f"{(i + 0.5) / fps:.4f}" for i in frames]
        jobs.append([os.path.join(here, "sheet"), video, os.path.join(out, f"join{n:02d}.jpg"), "8", "240", *times])
        f.write(f"join {n} at {cut:.3f}s\n")
        f.writelines(f"  {i / fps:8.3f}  {level(i / fps, 1 / fps):6.1f}{'  *' if i == frame else ''}\n" for i in frames)

# a few at a time: quick, without hogging the Mac while Edits is open
with ThreadPoolExecutor(3) as pool:
    list(pool.map(lambda job: subprocess.run(job, check=True, stdout=subprocess.DEVNULL), jobs))

hop = 0.02
env = [level(i * hop, hop) for i in range(int(total / hop))]
speech = sorted(env)[int(len(env) * 0.8)]
with open(os.path.join(out, "silences.txt"), "w") as f:
    f.write(f"threshold {speech - 25:.1f} dB (25 dB under speech); music or room noise can hide a gap\n")
    start = None
    for i, v in enumerate(env + [0]):
        if v < speech - 25:
            start = i if start is None else start
        else:
            if start is not None and (i - start) * hop >= 0.25:
                f.write(f"{start * hop:.2f} - {i * hop:.2f}  ({(i - start) * hop:.2f} s)\n")
            start = None
print(out)
