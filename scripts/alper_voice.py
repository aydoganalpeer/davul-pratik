"""Alper's own counting voice (12 Dec 2026, recordings Valentijnkade_2..6.m4a) -> sounds/voice/<lang>-<k>.mp3.
2: en "one and two and three and four and" x2   3: en "one two three four" x2   4: en "one e and a ..." x2
5: tr "bir iki üç dört" x2 (the second slow)    6: tr "bir ve iki ve üç ve dört ve" x2
Kept from the old Piper voices: tr-5..8, en-5..8, tr-e, tr-a, tr/en trip, let."""
import subprocess, numpy as np, sys
SR = 22050; OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/av'
V = '/home/claude/drum-lab/sounds/voice/'
def load(n):
    f = [x for x in __import__('glob').glob(f'/mnt/user-data/uploads/*Valentijnkade_{n}.m4a')][0]
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'highpass=f=70', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int16).astype(np.float64) / 32768
def dec(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int16).astype(np.float64) / 32768
H = int(SR * .01)
def env(x): return np.array([np.sqrt(np.mean(x[i:i + H] ** 2)) for i in range(0, len(x) - H, H)])
def segs(x, gap=.12, thr=30):
    e = 20 * np.log10(env(x) + 1e-9); on = e > e.max() - thr; out = []; i = 0; g = int(gap * 100)
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and (on[j] or on[j:j + g].any()): j += 1
            if j - i > 4: out.append([i, j])
            i = j
        else: i += 1
    return out  # in 10 ms frames
def valley(x, a, b, lo=.3, hi=.75):
    e = env(x)[a:b]; n = len(e); s = int(n * lo); t = int(n * hi)
    k = s + int(np.argmin(e[s:t])); return a + k
def cut(x, a, b):  # frames -> samples, 4 ms pre-roll, trim to the sound, fade out
    y = x[max(0, a * H - int(.004 * SR)): b * H + int(.02 * SR)].copy()
    pk = np.abs(y).max(); idx = np.where(np.abs(y) > pk * .02)[0]
    y = y[max(0, idx[0] - int(.004 * SR)): idx[-1] + int(.015 * SR)]
    f = int(.02 * SR); y[-f:] *= np.linspace(1, 0, f); f0 = int(.002 * SR); y[:f0] *= np.linspace(0, 1, f0)
    return y
def lvl(d): pk = np.abs(d).max(); m = np.abs(d) > pk * .06; return np.sqrt(np.mean(d[m] ** 2))
def med(c):  # the instance closest to the median length and level
    L = np.array([len(y) for y in c]); R = np.array([lvl(y) for y in c])
    sc = np.abs(L - np.median(L)) / np.median(L) + np.abs(R - np.median(R)) / np.median(R)
    return c[int(np.argmin(sc))], int(np.argmin(sc))
W = {}
# tr numbers 1-4: the first (crisp) take; the second take is drawn out
x = load(5); S = segs(x); assert len(S) == 8, S
for n, (a, b) in enumerate(S[:4], 1): W[f'tr-{n}'] = cut(x, a, b)
# en numbers 1-4 (two takes: take the one closer to the median of the two... prefer the first if similar)
x = load(3); S = segs(x); assert len(S) == 8, S
for n in range(4):
    c = [cut(x, *S[n]), cut(x, *S[n + 4])]; W[f'en-{n + 1}'] = c[0] if abs(len(c[0]) - len(c[1])) < .06 * SR else min(c, key=len)
# en "and": every second word of file 2
x = load(2); S = segs(x, gap=.05, thr=25); assert len(S) == 16, len(S)
W['en-and'], i = med([cut(x, *S[k]) for k in range(1, 16, 2)])
# en "e" and "a" from file 4: number+e merged, then "and", then "a"
x = load(4); S = segs(x, gap=.05, thr=25)
nums = [s for s in S if s[1] - s[0] >= 30]; print('file4 numbers', len(nums), file=sys.stderr)
E_, A_ = [], []
for s in nums:
    v = valley(x, s[0], s[1], .45, .85); E_.append(cut(x, v, s[1]))
    nxt = [t for t in S if t[0] > s[1] and t[0] < s[1] + 70]
    if len(nxt) >= 2: A_.append(cut(x, *nxt[1]))
W['en-e'], _ = med(E_); W['en-a'], _ = med(A_)
# tr "ve": the second half of each "bir ve" segment
x = load(6); S = segs(x, gap=.05, thr=25)
VE = []
for s in S:
    if s[1] - s[0] < 45: continue
    v = valley(x, s[0], s[1], .3, .75); VE.append(cut(x, v, s[1]))
print('ve candidates', len(VE), [round(len(y) / SR, 2) for y in VE], file=sys.stderr)
W['tr-and'], _ = med(VE)
def tail(y, db=14):  # end where the level stays below peak - db (the vowel's long decay)
    e = 20 * np.log10(env(y) + 1e-9); k = len(e) - 1
    while k > 0 and e[k] < e.max() - db: k -= 1
    y = y[:min(len(y), (k + 4) * H)].copy(); f = int(.03 * SR); y[-f:] *= np.linspace(1, 0, f); return y
W['tr-and'] = tail(W['tr-and'])
# levels: numbers like the old numbers, syllables a bit softer (0.8), as before
for L in ['tr', 'en']:
    ref = np.mean([lvl(dec(f'{V}{L}-{n}.mp3')) for n in range(5, 9)]) if L == 'en' else None
for k, y in W.items():
    L = k[:2]; ref_old = np.mean([lvl(dec(f'{V}{L}-{n}.mp3')) for n in (1, 2, 3, 4)])
    target = ref_old * (1 if k[3:].isdigit() else .8)
    g = min(target / lvl(y), .95 / np.abs(y).max()); y = y * g
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '48k', f'{OUT}/{k}.mp3'], input=pcm, check=True)
    print(k, '%.3f s' % (len(y) / SR), 'gain %.2f' % g)
