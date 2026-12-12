"""All I Want for Christmas Is You (Mariah Carey): full song from the drum chart Alper sent (12 Dec 2026), written in play
order, 114 bars on a triplet grid (sub 3: each beat = 3 slots). The chart starts at 0:50 of the recording (the slow
intro before has no drums): bar 0 here = the chart's first bar. Map from the album audio, see scripts/all_i_want_map.json.
Run from the repo root: python3 scripts/all_i_want.py   (safe to run twice), then python3 scripts/easier.py"""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}

def bar(**parts):  # parts: instrument -> slot indices (0..11), or 'f:<slots>' for flams on the snare
    b = {}
    for k, v in parts.items():
        s = ['-'] * 12
        for i in v: s[i] = 'x'
        b[k] = ''.join(s)
    return b
Q = [0, 3, 6, 9]                                       # the four beats
G   = bar(HH=Q, SN=[3, 9], BD=Q)                       # groove: hi-hat and kick on every beat, snare 2 and 4
GC  = bar(CR=[0], HH=[3, 6, 9], SN=[3, 9], BD=Q)       # the same with a crash on 1
REST = {"SN": "------------"}
I3  = bar(T1=[0, 1, 3, 5], T2=[6, 7, 8, 9, 10], FT=[11])            # intro: triplet fill down the toms
I4  = bar(FT=[0], BD=[0], SN=[2, 3, 5, 6, 8, 9, 11])                 # intro: shuffle on the snare
FA  = bar(HH=[0, 3], BD=Q, SN=[3, 5], T2=[6, 7, 8], FT=[9, 10, 11])
FB  = bar(HH=[0, 3, 6], BD=Q, SN=[3, 7, 8, 9], T2=[10, 11])
FC  = bar(HH=[0], BD=Q, SN=[2, 3, 5, 6, 8, 9], T2=[10, 11])
FD  = bar(HH=[0, 3], BD=Q, SN=[3, 5, 6, 8], T2=[9, 10, 11])
FE  = bar(HH=[0, 3, 6], BD=Q, SN=[3, 9], T2=[10, 11])
FF  = bar(HH=[0, 3], BD=Q, SN=[3, 5, 6, 7, 8, 9], T2=[10, 11])
B15 = bar(CR=[0], HH=[3, 6, 9], BD=Q, SN=[3, 9, 11])
FK  = bar(HH=[0], BD=Q, SN=[1, 2, 3, 4, 5, 6, 7, 8], T2=[9], FT=[10, 11])
FG  = bar(HH=[0, 3], BD=Q, SN=[3, 5, 6, 9], T1=[8], T2=[10, 11])
STOP = bar(CR=[0, 3], SN=[3], BD=[0, 3])                            # crash on 1 and 2, then rests on 3 and 4
BR1 = bar(SN=[5, 6, 7, 8, 9, 10, 11])                                # break: from the last triplet of 2, crescendo
BR2 = bar(SN=[0, 2, 3, 5, 6, 8, 9], FT=[2, 3, 5, 6, 8], T2=[10, 11])
BR2['SN'] = 'f' + BR2['SN'][1:]                                      # flam on 1
FI  = bar(HH=[0], BD=Q, SN=[2, 3, 4, 5, 6, 7, 8, 9], T2=[10, 11])
FJ  = bar(HH=[0], BD=Q, SN=[1, 2, 3, 4, 5, 6, 7, 8, 9], T2=[10, 11])
END = bar(HH=[0, 3], BD=Q, SN=[3], T2=[6, 7, 8], FT=[9, 10, 11])
g = lambda n: [dict(G) for _ in range(n)]
L = lambda tr, nl, en, bars: {"name": T(tr, nl, en), "bars": [dict(b) for b in bars]}
lines = [
  L('Giriş', 'Intro', 'Intro', [{"mr": 2}, I3, I4]),                 # two bars rest (multi-bar rest, counts as 2)
  L('Kıta 1', 'Couplet 1', 'Verse 1', [GC] + g(14) + [FA]),
  L('Nakarat 1', 'Refrein 1', 'Chorus 1', [GC] + g(6) + [FB, GC] + g(2) + [FC]),
  L('Kıta 2', 'Couplet 2', 'Verse 2', [GC] + g(6) + [FB] + g(7) + [FD]),
  L('Nakarat 2', 'Refrein 2', 'Chorus 2', [GC] + g(2) + [FE, GC] + g(2) + [FB, GC] + g(2) + [FF]),
  L('Köprü', 'Brug', 'Bridge', [GC] + g(6) + [FE, GC, G, GC, G, GC, G, B15, FK]),
  L('Kıta 3', 'Couplet 3', 'Verse 3', [GC] + g(6) + [FB]),
  L('Nakarat 3', 'Refrein 3', 'Chorus 3', [GC] + g(2) + [FG, GC, GC, GC, STOP]),
  L('Ara', 'Break', 'Break', [BR1, BR2]),
  L('Son nakarat', 'Laatste refrein', 'Last chorus', [GC] + g(2) + [FE, GC] + g(2) + [FC]),
  L('Çıkış (ses kısılarak biter)', 'Outro (fade-out)', 'Outro (fades out)', [GC] + g(2) + [FI, GC] + g(2) + [FJ, GC] + g(2) + [END]),
]
n = sum(b.get('mr', 1) for l in lines for b in l['bars']); assert n == 114, n
mp = json.load(open('scripts/all_i_want_map.json'))
ex = {
  "id": "all-i-want", "cat": "sarki", "artist": "Mariah Carey", "genre": "pop", "song": True, "start": 0,
  "level": 1, "ts": "4/4", "sub": 3, "bpm": 150, "goal": 150, "songBpm": 150,
  "title": T("All I Want for Christmas Is You", "All I Want for Christmas Is You", "All I Want for Christmas Is You"),
  "tip": T(
    "Davul şarkının 0:50’sinde giriyor; ondan önceki yavaş giriş sadece piyano ve ses. Bütün şarkı tek groove: hi-hat ve kick her vuruşta, trampet 2 ve 4’te. His shuffle: ataklar triplet (“1 trip let”). Her bölüm crash’le başlar, bölüm sonlarında trampet ve tomlarda triplet atak. Son nakarattan önce bir durak ve trampette bir crescendo var. Tempo hızlı (150): önce şarkının hızını düşürüp çal.",
    "De drums komen op 0:50 binnen; het trage begin daarvoor is alleen piano en zang. Het hele nummer is één groove: hi-hat en kick op elke tel, snare op 2 en 4. Het gevoel is shuffle: de fills zijn triolen (“1 trip let”). Elk deel begint met een crash, aan het eind van een deel een triolenfill op snare en toms. Voor het laatste refrein een stop en een crescendo op de snare. Het tempo is hoog (150): speel eerst met het nummer langzamer.",
    "The drums come in at 0:50; the slow intro before that is just piano and voice. The whole song is one groove: hi-hat and kick on every beat, snare on 2 and 4. The feel is a shuffle: the fills are triplets (“1 trip let”). Every section starts with a crash, and ends with a triplet fill on snare and toms. Before the last chorus there is a stop and a crescendo on the snare. The tempo is fast (150): first play along with the song slowed down."),
  "ytq": "Mariah Carey All I Want for Christmas Is You",
  "yt": {"id": "fRyhqobl0sk", "map": mp},
  "lines": lines,
}
E = d['exercises']; ids = [e['id'] for e in E]
assert 'all-i-want' not in ids or E[ids.index('all-i-want')].get('cat') == 'sarki'
if ex['id'] in ids: E[ids.index(ex['id'])] = ex
else:
    last = max(i for i, e in enumerate(E) if e.get('cat') == 'sarki'); E.insert(last + 1, ex)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', n, 'bars', len(mp), 'map points')
