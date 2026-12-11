"""Like a Stone (Audioslave): full song from the drum chart Alper sent (11 Dec 2026), 129 bars in play order.
Bars the screenshots don't show are the plain groove. Run from the repo root: python3 scripts/like_a_stone.py"""
import json, sys
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
SN, BD = "--x---x-", "x---xx--"                     # snare 2 and 4, kick 1, 3 and the "and" of 3
G   = {"HH": "xxxxxxxx", "SN": SN, "BD": BD}        # the groove
GC  = {"CR": "x-------", "HH": "-xxxxxxx", "SN": SN, "BD": BD}   # new section: crash on 1
GO  = {"HH": "xxxxxxxo", "SN": SN, "BD": BD}        # last bar before a new section: open hi-hat on 4&
G4  = {"HH": "xxxxxxo-", "SN": SN, "BD": BD}        # open hi-hat (quarter) with the snare on 4
S1  = {"CR": "x-------", "FT": "-xxxxxxx", "SN": SN, "BD": BD}   # solo: the groove on the floor tom
S   = {"FT": "xxxxxxxx", "SN": SN, "BD": BD}
Q1  = {"CR": "x-------", "HH": "--x-x-x-", "BD": "x------x"}     # quiet verse: hi-hat quarters
QA  = {"HH": "x-x-x-x-", "BD": "x-------"}
QB  = {"HH": "x-x-x-x-", "BD": "x------x"}
B1  = {"CR": "x-------", "SN": "xxxxxxxx", "FT": "-xxxxxxx", "BD": "xxxxxxxx", "txt": "cresc."}  # build-up
B2  = {"SN": "xxxxxxxx", "FT": "xxxxxxxx", "BD": "xxxxxxxx"}
def sec(first, n, last=None, mid=G):
    bars = [dict(first)] + [dict(mid) for _ in range(n - 2)] + [dict(last or mid)]
    return bars
L = lambda tr, nl, en, bars: {"name": T(tr, nl, en), "bars": bars}
lines = [
  L('Giriş', 'Intro', 'Intro', sec(GC, 8)),
  L('Kıta 1', 'Couplet 1', 'Verse 1', sec(G, 16, GO)),
  L('Nakarat 1', 'Refrein 1', 'Chorus 1', sec(GC, 16, GO)),
  L('Ara', 'Tussenstuk', 'Interlude', sec(GC, 4, GO)),
  L('Kıta 2', 'Couplet 2', 'Verse 2', sec(G, 16, GO)),
  L('Nakarat 2', 'Refrein 2', 'Chorus 2', sec(GC, 18, G4)),
  L('Gitar solosu', 'Gitaarsolo', 'Guitar solo', sec(S1, 16, mid=S)),
  L('Kıta 3 (sakin)', 'Couplet 3 (rustig)', 'Verse 3 (quiet)', [{"BD": "x-------"}, {"mr": 7}, dict(Q1), dict(QA), dict(QB), dict(QA), dict(QB), dict(QA)]),
  L('Yükseliş', 'Opbouw', 'Build-up', [dict(B1), dict(B2)]),
  L('Nakarat 3', 'Refrein 3', 'Chorus 3', sec(GC, 16)),
  L('Bitiş', 'Slot', 'Ending', [dict(GC), dict(G4), {"CR": "x-------", "BD": "x-------"}]),
]
n = sum(b.get('mr', 1) for l in lines for b in l['bars']); assert n == 129, n
MAP = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
old = next((e for e in d['exercises'] if e['id'] == 'like-a-stone'), None)
mp = MAP or (old and old.get('yt', {}).get('map'))
ex = {
  "id": "like-a-stone", "cat": "sarki", "artist": "Audioslave", "genre": "rock", "song": True, "start": 0,
  "level": 1, "ts": "4/4", "sub": 2, "bpm": 108, "goal": 108,
  "title": T("Like a Stone", "Like a Stone", "Like a Stone"),
  "tip": T(
    "Bütün şarkı tek bir groove: hi-hat sekizlik, trampet 2 ve 4'te, kick 1, 3 ve 3'ün “ve”sinde. Nakarat, ara ve solo crash'le başlar; yeni bölümden önceki ölçünün son sekizliğinde (4'ün “ve”si) hi-hat açılır. Gitar solosunda aynı groove'u hi-hat yerine yer tomunda çal. Üçüncü kıta sakin: önce sadece 1'de kick ve uzun sus, sonra dörtlük hi-hat ve 1'de kick (ölçü aşırı 4'ün “ve”sinde de). Son nakarattan önce iki ölçü trampet, yer tomu ve kick sekizlik, gittikçe güçlenerek. Bölüm düğmeleriyle istediğin yere atla.",
    "Het hele nummer is één groove: achtsten op de hi-hat, snare op 2 en 4, kick op 1, 3 en 3-en. Refrein, tussenstuk en solo beginnen met een crash; in de maat vóór een nieuw deel gaat de hi-hat open op de laatste achtste (4-en). In de gitaarsolo speel je dezelfde groove op de floortom in plaats van de hi-hat. Couplet 3 is rustig: eerst alleen een kick op 1 en een lange rust, dan kwarten op de hi-hat met een kick op 1 (om de maat ook op 4-en). Vóór het laatste refrein twee maten achtsten op snare, floortom en kick, steeds harder. Spring met de knoppen naar elk deel.",
    "The whole song is one groove: eighths on the hi-hat, snare on 2 and 4, kick on 1, 3 and the “and” of 3. The chorus, interlude and solo start with a crash; in the bar before a new section the hi-hat opens on the last eighth (the “and” of 4). In the guitar solo, play the same groove on the floor tom instead of the hi-hat. Verse 3 is quiet: first just a kick on 1 and a long rest, then quarters on the hi-hat with a kick on 1 (every other bar also on the “and” of 4). Before the last chorus, two bars of eighths on snare, floor tom and kick, getting louder. Jump anywhere with the section buttons."),
  "ytq": "Audioslave Like a Stone",
  "lines": lines,
}
if mp: ex["yt"] = {"id": "Wo7qhT7lBXw", "map": mp}
E = d['exercises']; ids = [e['id'] for e in E]
if ex['id'] in ids: E[ids.index(ex['id'])] = ex
else:
    last = max(i for i, e in enumerate(E) if e.get('cat') == 'sarki'); E.insert(last + 1, ex)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', n, 'bars', len(mp) if mp else 0, 'map points')
