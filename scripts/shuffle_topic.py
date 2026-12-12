"""Shuffle topic (Groove ve koordinasyon): the shuffle grooves Alper sent on 11 Dec 2026, easy to hard.
Triplet grid (sub 3): per beat 1, middle, last. 'g' ghost note, 'X' accent. Run from the repo root."""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
HH = "x-xx-xx-xx-x"
HHR = "x.xx.xx.xx.x"   # same shuffle with the middle rest written (eighth, eighth rest, eighth under the 3)
def ex(i, lv, goal, title, tip, SN, BD):
    return {"id": i, "cat": "temel", "level": lv, "ts": "4/4", "sub": 3, "bpm": 60, "goal": goal, "title": title, "tip": tip,
            "lines": [{"bars": [{"HH": HH, "SN": SN, "BD": BD}]}]}
GH = T("Parantezli notalar ghost: baget trampete çok alçaktan, çok hafif düşer. Aksanlı trampet güçlü.",
       "De noten tussen haakjes zijn ghostnoten: de stok valt van heel laag en heel zacht op de snare. De snare met accent is luid.",
       "The notes in brackets are ghost notes: the stick drops onto the snare from very low, very softly. The accented snare is loud.")
new = [
  {"id": "shuf-intro", "cat": "temel", "level": 1, "ts": "4/4", "sub": 3, "bpm": 60, "goal": 100,
   "title": T("Üçlemelerden shuffle’a", "Van triolen naar shuffle", "From triplets to shuffle"),
   "tip": T("1. ölçüde hi-hat’te bütün üçlemeler: her vuruşa üç eşit nota, “1 trip let, 2 trip let…”. 2. ölçüde ortadaki notayı boş bırak (sus): “1 – let, 2 – let…”. İşte shuffle: uzun–kısa, sallanan bir his. Sadece sağ elle hi-hat. Sonraki egzersizlerde de böyle yazılı: her üçlemede üç değer, ortada sus.",
            "In maat 1 alle triolen op de hi-hat: drie gelijke noten per tel, “1 trip let, 2 trip let…”. In maat 2 laat je de middelste noot weg (rust): “1 – let, 2 – let…”. Dat is de shuffle: een swingend lang–kort gevoel. Alleen de rechterhand op de hi-hat. Zo staat het ook in de volgende oefeningen: drie waarden per triool, met de rust in het midden.",
            "In bar 1, all the triplets on the hi-hat: three even notes per beat, “1 trip let, 2 trip let…”. In bar 2, leave the middle note out (a rest): “1 – let, 2 – let…”. That is the shuffle: a swinging long–short feel. Right hand only, on the hi-hat. The next exercises are written the same way: three values in each triplet, the rest in the middle."),
   "lines": [{"bars": [{"HH": "xxxxxxxxxxxx"}, {"HH": HHR}]}]},
  ex("shuf-kick-3", 2, 120,
     T("Shuffle: 3’ün son tripletinde kick", "Shuffle: kick op de laatste triool van 3", "Shuffle: kick on the last triplet of 3"),
     T("Temel shuffle’a bir kick eklenir: 1, 3 ve 3’ün son tripleti (hi-hat’le birlikte). Trampet 2 ve 4’te.",
       "Bij de basisshuffle komt één kick: op 1, 3 en de laatste triool van 3 (samen met de hi-hat). Snare op 2 en 4.",
       "One kick is added to the basic shuffle: on 1, 3 and the last triplet of 3 (together with the hi-hat). Snare on 2 and 4."),
     "---x-----x--", "x-----x-x---"),
  ex("shuf-kick-2", 2, 110,
     T("Shuffle: 2’nin son tripletinde kick", "Shuffle: kick op de laatste triool van 2", "Shuffle: kick on the last triplet of 2"),
     T("Kick 1’de, 2’nin son tripletinde ve 3’te: kick 3’e küçük bir ön vuruşla gelir. Trampet 2 ve 4’te.",
       "Kick op 1, op de laatste triool van 2 en op 3: de kick komt met een kleine aanloop naar 3. Snare op 2 en 4.",
       "Kick on 1, on the last triplet of 2 and on 3: the kick leads into 3. Snare on 2 and 4."),
     "---x-----x--", "x----xx-----"),
  ex("shuf-kick-23", 2, 110,
     T("Shuffle: 2 ve 3’ün son tripletinde kick", "Shuffle: kick op de laatste triool van 2 en 3", "Shuffle: kick on the last triplet of 2 and 3"),
     T("Kick 1’de, sonra 2’nin ve 3’ün son tripletinde; 3’te kick yok. Trampet 2 ve 4’te.",
       "Kick op 1, daarna op de laatste triool van 2 en van 3; op 3 zelf geen kick. Snare op 2 en 4.",
       "Kick on 1, then on the last triplet of 2 and of 3; no kick on 3 itself. Snare on 2 and 4."),
     "---x-----x--", "x----x--x---"),
  ex("shuf-half", 2, 110,
     T("Half-time shuffle: trampet 3’te", "Half-time shuffle: snare op 3", "Half-time shuffle: snare on 3"),
     T("Yarım zaman: trampet sadece 3’te. Kick 1’de ve 4’ün son tripletinde, bir sonraki 1’e ön vuruş. Hi-hat aynı.",
       "Half-time: de snare alleen op 3. Kick op 1 en op de laatste triool van 4, als aanloop naar de volgende 1. Hi-hat hetzelfde.",
       "Half time: the snare only on 3. Kick on 1 and on the last triplet of 4, leading into the next 1. Same hi-hat."),
     "------x-----", "x----------x"),
  ex("shuf-ghost-1", 3, 100,
     T("Shuffle: ghost notalar ve aksanlar", "Shuffle: ghostnoten en accenten", "Shuffle: ghost notes and accents"),
     {k: v + " " + GH[k] for k, v in T(
       "1 ve 2’nin ortadaki tripletinde ghost nota; 3’te, 4’te ve 4’ün son tripletinde aksanlı trampet. Kick 1’de, 2’nin ve 3’ün son tripletinde.",
       "Ghostnoten op de middelste triool van 1 en 2; snare met accent op 3, 4 en de laatste triool van 4. Kick op 1 en op de laatste triool van 2 en 3.",
       "Ghost notes on the middle triplet of 1 and 2; accented snare on 3, 4 and the last triplet of 4. Kick on 1 and on the last triplet of 2 and 3.").items()},
     "-g--g-X--X-X", "x----x--x---"),
  ex("shuf-half-kick", 3, 120,
     T("Half-time shuffle: her son triplette kick", "Half-time shuffle: kick op elke laatste triool", "Half-time shuffle: kick on every last triplet"),
     {k: v + " " + GH[k] for k, v in T(
       "Aksanlı trampet sadece 3’te; 1, 2 ve 4’ün ortadaki tripletinde ghost nota. Kick 1’de ve her vuruşun son tripletinde.",
       "Snare met accent alleen op 3; ghostnoten op de middelste triool van 1, 2 en 4. Kick op 1 en op de laatste triool van elke tel.",
       "Accented snare only on 3; ghost notes on the middle triplet of 1, 2 and 4. Kick on 1 and on the last triplet of every beat.").items()},
     "-g--g-X---g-", "x-x--x--x--x"),
  ex("shuf-ghost-24", 3, 100,
     T("Shuffle: ghost notalar, trampet 2 ve 4’te", "Shuffle: ghostnoten, snare op 2 en 4", "Shuffle: ghost notes, snare on 2 and 4"),
     {k: v + " " + GH[k] for k, v in T(
       "Aksanlı trampet 2 ve 4’te, her vuruşun ortadaki tripletinde ghost nota. Kick 1’de, 1’in ve 2’nin son tripletinde ve 3’te.",
       "Snare met accent op 2 en 4, op de middelste triool van elke tel een ghostnoot. Kick op 1, op de laatste triool van 1 en 2, en op 3.",
       "Accented snare on 2 and 4, a ghost note on the middle triplet of every beat. Kick on 1, on the last triplet of 1 and 2, and on 3.").items()},
     "-g-Xg--g-Xg-", "x-x--xx-----"),
]
E = d['exercises']; ids = [e['id'] for e in E]
at = ids.index('bb-shuffle') + 1
for e in new:
    if e['id'] in ids: E[ids.index(e['id'])] = e
    else: E.insert(at, e); at += 1; ids = [x['id'] for x in E]
# the Purdie shuffle is the half-time shuffle already in Stiller: accent on 3 as in Alper's chart
hs = next(e for e in E if e['id'] == 'stil-halftime-shuffle')
hs['lines'][0]['bars'][0]['SN'] = "-g--g-Xg--g-"
hs['easier'] = 'shuffle'  # page shows: too hard? start with the basics (the lesson)
hs['title'] = T("Half-time shuffle (Purdie)", "Half-time shuffle (Purdie)", "Half-time shuffle (Purdie)")
steps = ["shuf-intro", "bb-shuffle", "shuf-kick-3", "shuf-kick-2", "shuf-kick-23", "shuf-ghost-24",   # triplets, then the normal shuffle
         "shuf-half", "shuf-ghost-1", "shuf-half-kick", "stil-halftime-shuffle"]                  # then the half-time shuffle
topic = {"id": "shuffle", "cat": "temel", "no": 6, "level": 2, "title": T("Shuffle", "Shuffle", "Shuffle"),
  "intro": T(
    "Shuffle üçlemelerden (triplet) oluşur: her vuruş üç eşit parçaya bölünür. Ama üçlemenin hepsini çalmayız: hi-hat’te ortadaki notayı boş bırakırız, orada bir sus var. Geriye uzun–kısa, sallanan bir his kalır.\nÖnce üçlemelerden shuffle’a geç, sonra normal shuffle (trampet 2 ve 4’te), en sonda half-time shuffle (trampet sadece 3’te). Ghost notalı groove’lar her bölümün sonunda. 60’ta başla, oturunca tempoyu artır.",
    "Een shuffle bestaat uit triolen: elke tel wordt in drie gelijke delen verdeeld. Maar we spelen niet alle drie: op de hi-hat laten we de middelste noot weg, daar staat een rust. Wat overblijft is een swingend lang–kort gevoel.\nGa eerst van triolen naar de shuffle, dan de gewone shuffle (snare op 2 en 4) en tot slot de half-time shuffle (snare alleen op 3). De grooves met ghostnoten komen aan het eind van elk deel. Begin op 60 en verhoog het tempo als het goed zit.",
    "A shuffle is built from triplets: every beat is split into three even parts. But we don’t play all three: on the hi-hat we leave the middle note out, there’s a rest there. What’s left is a swinging long–short feel.\nFirst go from triplets to the shuffle, then the normal shuffle (snare on 2 and 4), and finally the half-time shuffle (snare only on 3). The grooves with ghost notes come at the end of each part. Start at 60 and raise the tempo once it sits."),
  "theory": "shuffle",
  "steps": [{"ex": s} for s in steps], "tags": "shuffle triplet triool half-time purdie ghost blues"}
TP = d['topics']; tids = [t['id'] for t in TP]
for t in TP:
    if t.get('cat') == 'temel' and t['id'] != 'shuffle' and t.get('no', 0) >= 6 and 'shuffle' not in tids: t['no'] += 1
if 'shuffle' in tids: topic['no'] = TP[tids.index('shuffle')]['no']; TP[tids.index('shuffle')] = topic  # keep its place
else: TP.insert(tids.index('bilinen'), topic)
assert all(any(e['id'] == s for e in E) for s in steps)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
TH = json.load(open('theory.json'))
X = lambda bars, cap: {"t": "ex", "cap": cap, "ex": {"ts": "4/4", "sub": 3, "bpm": 60, "lines": [{"bars": bars}]}}
lesson = {"id": "shuffle", "title": T("Üçlemeler ve shuffle", "Triolen en shuffle", "Triplets and the shuffle"),
  "intro": T("Üç eşit nota, ortadaki boş: shuffle.", "Drie gelijke noten, de middelste weg: shuffle.", "Three even notes, the middle one left out: shuffle."),
  "blocks": [
    {"t": "p", "text": T("Shuffle üçlemelerden (triplet) oluşur. Üçleme: bir vuruşa üç eşit nota. Sayarken her vuruşu üçe böl: “1 trip let, 2 trip let, 3 trip let, 4 trip let”.",
                         "Een shuffle bestaat uit triolen. Een triool: drie gelijke noten op één tel. Verdeel bij het tellen elke tel in drieën: “1 trip let, 2 trip let, 3 trip let, 4 trip let”.",
                         "A shuffle is built from triplets. A triplet: three even notes on one beat. When you count, split every beat in three: “1 trip let, 2 trip let, 3 trip let, 4 trip let”.")},
    X([{"HH": "xxxxxxxxxxxx"}], T("Önce bütün üçlemeler: hi-hat’te her vuruşa üç nota.", "Eerst alle triolen: drie noten per tel op de hi-hat.", "First all the triplets: three notes per beat on the hi-hat.")),
    {"t": "p", "text": T("Shuffle’da üçlemenin hepsini çalmayız: hi-hat’te ortadaki notayı boş bırakırız. Orada bir sus var. “1 – let, 2 – let…”: geriye uzun–kısa, sallanan bir his kalır.",
                         "In een shuffle spelen we niet de hele triool: op de hi-hat laten we de middelste noot weg. Daar staat een rust. “1 – let, 2 – let…”: wat overblijft is een swingend lang–kort gevoel.",
                         "In a shuffle we don’t play the whole triplet: on the hi-hat we leave the middle note out. There’s a rest there. “1 – let, 2 – let…”: what’s left is a swinging long–short feel.")},
    X([{"HH": HHR}], T("Ortadaki nota sus: işte shuffle.", "De middelste noot is een rust: dat is de shuffle.", "The middle note is a rest: that’s the shuffle.")),
    {"t": "p", "text": T("Aynı ritim böyle de yazılabilir: sus yazılmaz, önceki nota onun yerini de tutar. Triplet içinde bir dörtlük ve bir sekizlik olur. Kulağa aynı gelir ve başka notalarda shuffle’ı çoğu zaman böyle görürsün. Bu uygulamada üçlemeleri hep sus işaretiyle, üç değer olarak yazıyoruz.",
                         "Hetzelfde ritme kun je ook zo schrijven: de rust valt weg en de noot ervoor duurt door. In de triool staan dan een kwartnoot en een achtste. Het klinkt precies hetzelfde, en in andere bladmuziek zie je de shuffle vaak zo. In deze app schrijven we triolen altijd met de rust erbij, als drie waarden.",
                         "The same rhythm can also be written like this: the rest is left out and the note before it lasts through it. Inside the triplet you get a quarter note and an eighth. It sounds exactly the same, and other sheet music often writes the shuffle this way. In this app we always write triplets with the rest, as three values.")},
    dict(X([{"HH": HH}], T("Aynı shuffle, kısa yazılışı: triplet içinde dörtlük + sekizlik.", "Dezelfde shuffle, korte schrijfwijze: kwart + achtste in de triool.", "The same shuffle, short way of writing: quarter + eighth inside the triplet.")), ex=dict(X([{"HH": HH}], None)["ex"], short3=True)),
    {"t": "h", "text": T("Normal shuffle", "Gewone shuffle", "Normal shuffle")},
    {"t": "p", "text": T("Hi-hat aynı kalır; kick 1 ve 3’te, trampet 2 ve 4’te.", "De hi-hat blijft hetzelfde; kick op 1 en 3, snare op 2 en 4.", "The hi-hat stays the same; kick on 1 and 3, snare on 2 and 4.")},
    X([{"HH": HH, "SN": "---x-----x--", "BD": "x-----x-----"}], T("Normal shuffle.", "Gewone shuffle.", "Normal shuffle.")),
    {"t": "h", "text": T("Half-time shuffle", "Half-time shuffle", "Half-time shuffle")},
    {"t": "p", "text": T("Hi-hat yine aynı, ama trampet sadece 3’te: ölçü yarı hızda gibi hissedilir. Kick 1’de ve 4’ün son notasında, bir sonraki 1’e ön vuruş.",
                         "De hi-hat is weer hetzelfde, maar de snare komt alleen op 3: de maat voelt half zo snel. Kick op 1 en op de laatste noot van 4, als aanloop naar de volgende 1.",
                         "The hi-hat is the same again, but the snare only comes on 3: the bar feels half as fast. Kick on 1 and on the last note of 4, leading into the next 1.")},
    X([{"HH": HH, "SN": "------x-----", "BD": "x----------x"}], T("Half-time shuffle.", "Half-time shuffle.", "Half-time shuffle.")),
    {"t": "p", "text": T("Sonraki adım: hi-hat’in boş bıraktığı ortadaki yere trampette çok hafif bir nota, ghost nota. En ünlüsü half-time shuffle’ın bu hali (Purdie shuffle). Bütün groove’lar kolaydan zora “Groove ve koordinasyon → Shuffle” konusunda.",
                         "De volgende stap: op de lege middelste plek van de hi-hat een heel zachte noot op de snare, een ghostnoot. De bekendste is deze versie van de half-time shuffle (Purdie shuffle). Alle grooves van makkelijk naar moeilijk staan in het onderwerp “Groove en coördinatie → Shuffle”.",
                         "The next step: on the empty middle spot of the hi-hat, a very soft note on the snare, a ghost note. The best known is this version of the half-time shuffle (the Purdie shuffle). All the grooves, easy to hard, are in the “Groove and coordination → Shuffle” topic.")},
    {"t": "h", "text": T("Çalmaya başla", "Begin met spelen", "Start playing")},
    {"t": "songs", "items": ["shuf-intro", "bb-shuffle", "shuf-half", "stil-halftime-shuffle"]},
  ]}
L = TH['lessons']; lids = [l['id'] for l in L]
if 'shuffle' in lids: L[lids.index('shuffle')] = lesson
else: L.insert(lids.index('yapi-taslari') + 1, lesson)
json.dump(TH, open('theory.json', 'w'), ensure_ascii=False, indent=1)
print('ok', [(t['id'], t['no']) for t in TP if t.get('cat') == 'temel'])
