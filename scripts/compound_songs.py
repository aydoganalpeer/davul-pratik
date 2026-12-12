"""Common beats: 6/8 groove + Nothing Else Matters, and I'd Rather Go Blind under the 12/8 groove (Alper, 12 Dec 2026).
Order in Bilinen beat'ler: Vultures -> 6/8 -> Nothing Else Matters -> 12/8 -> I'd Rather Go Blind -> Shuffle ...
Run from the repo root: python3 scripts/compound_songs.py   (safe to run twice), then python3 scripts/easier.py"""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
X = d['exercises']

# I'd Rather Go Blind: album audio Bcus42ihkTI (Etta James - Topic, "Provided to YouTube by Universal Music Group", Tell Mama).
# Measured 12 Dec in the app browser: DP beat tracking at the dotted quarter (≈54.9 slowing to ≈53.6), bar points from a
# local line through ±6 beats. Bar 1: snare on even beats (2, 4); kick profile 1, 2a, 3, 3a; the song starts with a pickup
# one triplet eighth before bar 0 (0.48 s). Intro 4 bars, verse 1 = bars 4-11 (lyric lines on beat 2 every 2 bars),
# first chorus bars 12-15, verse 2 from bar 16. Check windows (2 bars) within ±30 ms.
BLIND = [[0, 0.836], [1, 5.166], [2, 9.487], [3, 13.811], [4, 18.148], [5, 22.499], [6, 26.868], [7, 31.236], [8, 35.604],
         [9, 39.969], [10, 44.349], [11, 48.752], [12, 53.177], [13, 57.604], [14, 62.017], [15, 66.428], [16, 70.834]]
# Nothing Else Matters: album audio ozXZnwYTMbs (Metallica - Topic, "Provided to YouTube by Blackened Recordings", Remastered).
# Constant tempo 142.24 eighths/min (bar of 6/8 = 2.531 s); drums enter with crash + kick at 59.41 s (bar 25 of Alper's chart,
# "0:59"). Snare on the 4th eighth in every bar, kick on the 6th eighth every second bar. Verse 1 in the audio is 9 bars
# (4 lyric lines of 2 bars + one bar), verse 2 starts at chart bar 34; the loop is the 4 lines (8 bars, A B A B A B A B).
NEM = [[0, 59.412], [8, 79.659]]

new = [
  {"id": "bb-68", "cat": "temel", "level": 1, "ts": "6/8", "sub": 3, "bpm": 40, "goal": 60,
   "title": T("6/8 groove", "6/8-groove", "6/8 groove"),
   "tip": T("6/8’de bir ölçüde altı sekizlik var ve iki büyük vuruşa ayrılıyor: “1 & a 2 & a” (ya da “1 2 3 4 5 6”). Hi-hat altı sekizliğin hepsinde, kick 1’de, trampet 2’de, yani ölçünün ortasında (dördüncü sekizlik). Tempo büyük vuruşa göre (noktalı dörtlük). Yavaş rock baladlarında ve 6/8’lik şarkılarda çok sık.",
            "In 6/8 heeft een maat zes achtsten, verdeeld in twee grote tellen: “1 & a 2 & a” (of “1 2 3 4 5 6”). Hi-hat op alle zes achtsten, kick op 1, snare op 2, dus midden in de maat (de vierde achtste). Het tempo telt de grote tel (gepunteerde kwart). Heel gewoon in trage rockballads en nummers in 6/8.",
            "In 6/8 a bar has six eighths, split into two big beats: “1 & a 2 & a” (or “1 2 3 4 5 6”). Hi-hat on all six eighths, kick on 1, snare on 2, the middle of the bar (the fourth eighth). The tempo counts the big beat (dotted quarter). Very common in slow rock ballads and songs in 6/8."),
   "lines": [{"bars": [{"HH": "xxxxxx", "SN": "---x--", "BD": "x-----"}]}],
   "songs": ["nem-68"]},
  {"id": "nem-68", "cat": "temel", "level": 2, "ts": "6/8", "sub": 3, "bpm": 40, "goal": 47,
   "artist": "Metallica", "songBpm": 47, "clip": 8,
   "title": T("Nothing Else Matters (Metallica)", "Nothing Else Matters (Metallica)", "Nothing Else Matters (Metallica)"),
   "tip": T("Metallica’nın “Nothing Else Matters” şarkısındaki 6/8 beat. Hi-hat altı sekizlik, kick 1’de, trampet 2’de (dördüncü sekizlik). İkinci ölçüde son sekizlikte (2’nin “a”sı) bir kick daha var, sonraki 1’e iter. “♪ Şarkıyla” modunda ilk kıta (8 ölçü, davulun girdiği yerden) döngüde çalar.",
            "De 6/8-beat uit “Nothing Else Matters” van Metallica. Hi-hat in zes achtsten, kick op 1, snare op 2 (de vierde achtste). In de tweede maat zit op de laatste achtste (de “a” van 2) nog een kick, die naar de volgende 1 duwt. In de modus “♪ Met het nummer” loopt het eerste couplet (8 maten, vanaf waar de drums inkomen) mee.",
            "The 6/8 beat from Metallica’s “Nothing Else Matters”. Six eighths on the hi-hat, kick on 1, snare on 2 (the fourth eighth). In the second bar there’s one more kick on the last eighth (the “a” of 2), pushing into the next 1. In “♪ With the song” mode the first verse (8 bars, from where the drums come in) loops."),
   "ytq": "Metallica Nothing Else Matters",
   "yt": {"id": "ozXZnwYTMbs", "map": NEM},
   "lines": [{"bars": [{"HH": "xxxxxx", "SN": "---x--", "BD": "x-----"},
                       {"HH": "xxxxxx", "SN": "---x--", "BD": "x----x"}]}]},
  {"id": "blind-128", "cat": "temel", "level": 2, "ts": "12/8", "sub": 3, "bpm": 45, "goal": 55,
   "artist": "Etta James", "songBpm": 55, "clip": 16,
   "title": T("I’d Rather Go Blind (Etta James)", "I’d Rather Go Blind (Etta James)", "I’d Rather Go Blind (Etta James)"),
   "tip": T("Etta James’in “I’d Rather Go Blind” şarkısındaki 12/8 groove. Hi-hat’te 12 sekizlik (her vuruşta üç, hafif), trampet 2 ve 4’te. Kick 1’de, 2’nin “a”sında (3’e iten vuruş), 3’te ve 3’ün “a”sında. “♪ Şarkıyla” modunda şarkının başı (giriş, ilk kıta ve ilk nakarat, 16 ölçü) döngüde çalar.",
            "De 12/8-groove uit “I’d Rather Go Blind” van Etta James. Twaalf achtsten op de hi-hat (drie per tel, zacht), snare op 2 en 4. Kick op 1, op de “a” van 2 (een duw naar 3), op 3 en op de “a” van 3. In de modus “♪ Met het nummer” loopt het begin van het nummer (intro, eerste couplet en eerste refrein, 16 maten) mee.",
            "The 12/8 groove from Etta James’s “I’d Rather Go Blind”. Twelve eighths on the hi-hat (three per beat, soft), snare on 2 and 4. Kick on 1, on the “a” of 2 (a push into 3), on 3 and on the “a” of 3. In “♪ With the song” mode the start of the song (intro, first verse and first chorus, 16 bars) loops."),
   "ytq": "Etta James I'd Rather Go Blind",
   "yt": {"id": "Bcus42ihkTI", "map": BLIND},
   "lines": [{"bars": [{"HH": "xxxxxxxxxxxx", "SN": "---x-----x--", "BD": "x----xx-x---"}]}]},
]
ids = {e['id'] for e in new}
X[:] = [e for e in X if e['id'] not in ids]
at = next(i for i, e in enumerate(X) if e['id'] == 'bb-128')
X[at:at] = new[:2]
at = next(i for i, e in enumerate(X) if e['id'] == 'bb-128') + 1
X[at:at] = new[2:]
b128 = next(e for e in X if e['id'] == 'bb-128')
b128['songs'] = ['blind-128']

bil = next(t for t in d['topics'] if t['id'] == 'bilinen')
steps = [s for s in bil['steps'] if s.get('ex') not in ids]
i = [s.get('ex') for s in steps].index('bb-128')
steps[i:i] = [{"ex": "bb-68"}, {"ex": "nem-68"}]
i = [s.get('ex') for s in steps].index('bb-128') + 1
steps[i:i] = [{"ex": "blind-128"}]
bil['steps'] = steps
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', [s['ex'] for s in steps][:8])
