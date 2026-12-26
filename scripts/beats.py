"""Beat hits of any audio file, measured (not a grid): python3 beats.py <audio> [start_s] [end_s]
Prints onset times per band. Hats/snare (HIGH) usually carry the pattern; pick the band that matches how he says it.
Cut/text frame = last frame at or before (hit - 0.02 s)."""
import sys, os, wave, array, math, subprocess, tempfile
src = sys.argv[1]; t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 60
wav = os.path.join(tempfile.mkdtemp(), 'a.wav')
subprocess.run(['afconvert', '-f', 'WAVE', '-d', 'LEI16@22050', '-c', '1', src, wav], check=True)
w = wave.open(wav); sr = w.getframerate(); w.setpos(int(t0 * sr))
x = [v / 32768 for v in array.array('h', w.readframes(int((t1 - t0) * sr)))]
def lp(sig, fc):
    a = math.exp(-2 * math.pi * fc / sr); y = 0.0; o = []
    for v in sig: y = (1 - a) * v + a * y; o.append(y)
    return o
l150 = lp(lp(x, 150), 150); l2k = lp(x, 2000); l5k = lp(x, 5000)
bands = {'LOW': l150, 'MID': [b - a for a, b in zip(l150, l2k)], 'HIGH': [v - b for v, b in zip(x, l5k)]}
hop = int(sr * 0.005)
for name, s in bands.items():
    env = [10 * math.log10(sum(v * v for v in s[i:i + hop]) / hop + 1e-12) for i in range(0, len(s) - hop, hop)]
    hits, last = [], -1
    for i in range(8, len(env) - 1):
        rise = env[i] - min(env[i - 8:i])
        if rise > 8 and env[i] >= env[i + 1] and (i - last) * 0.005 > 0.09: hits.append(t0 + i * 0.005); last = i
    print(name, ' '.join('%.3f' % t for t in hits))
