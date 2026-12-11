"""Creep (Radiohead): the 16th-note kick beat `kick-pop` is this song's beat (Alper, 12 Dec 2026).
The exercise gets the song's name and its first verse (16 bars) loops with the official album audio.
Run from the repo root: python3 scripts/creep_clip.py   (safe to run twice)"""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
# album audio 9RfVp-GhKfs (Radiohead - Topic, "Provided to YouTube by Beggars Group"), measured 12 Dec:
# DP beat tracking (≈93 BPM, slowing to ≈92), bar 1 from the kick (1, 2a, 3) and snare (2, 4) profile,
# intro 7 bars, verse 1 = bars 7-22 (lyric lines every 2 bars from 18.94 s), chorus from bar 23 (60.0 s, loud guitar)
SONG = [[6, 16.162], [7, 18.71], [8, 21.27], [9, 23.833], [10, 26.399], [11, 28.962], [12, 31.531], [13, 34.073],
        [14, 36.662], [15, 39.231], [16, 41.823], [17, 44.4], [18, 46.984], [19, 49.587], [20, 52.185], [21, 54.809],
        [22, 57.421], [23, 60.016], [24, 62.593]]
V1 = 7
e = next(x for x in d['exercises'] if x['id'] == 'kick-pop')
e.update({
  "title": T("Creep (Radiohead)", "Creep (Radiohead)", "Creep (Radiohead)"),
  "artist": "Radiohead", "songBpm": 93, "bpm": 70, "goal": 93, "clip": 16,
  "tip": T("Radiohead’ın “Creep” şarkısındaki beat. Hi-hat sekizlik, trampet 2 ve 4’te; kick 1’de, 2’nin “a”sında (3’ten hemen önce, 3’e iten küçük vuruş) ve 3’te. İkinci ölçüde 3’ün ve 4’ün “ve”sinde de kick var. “♪ Şarkıyla” modunda şarkının ilk kıtası (16 ölçü) döngüde çalar.",
           "De beat uit “Creep” van Radiohead. Hi-hat in achtsten, snare op 2 en 4; kick op 1, op 2-a (vlak voor 3, een duwtje naar 3) en op 3. In de tweede maat ook een kick op 3-en en 4-en. In de modus “♪ Met het nummer” loopt het eerste couplet (16 maten) mee.",
           "The beat from Radiohead’s “Creep”. Eighth-note hi-hat, snare on 2 and 4; kick on 1, on the “a” of 2 (just before 3, a little push into it) and on 3. In the second bar there’s also a kick on the “and” of 3 and of 4. In “♪ With the song” mode the first verse (16 bars) loops."),
  "ytq": "Radiohead Creep",
  "yt": {"id": "9RfVp-GhKfs", "map": [[b - V1, t] for b, t in SONG]},
})
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', e['title']['tr'], len(e['yt']['map']), 'map points')
