"""Song-first draft of Sıfırdan başlayanlar (12 Dec 2026, Alper: "ben de derslerimi böyle yapıyorum"): every step starts
from a song (or a choice of 2-3 songs with the same beat), then at most two short supports (the beat itself, reading,
technique); theory lessons are small "read first" links. Shown only in the new layout (#yeni): paths.pro2 replaces
'baslangic' there. paths.firstSongs = the "İlk şarkıların" shelf on the new home: placeholders until Alper sends his
10 super simple beginner songs. Also adds g44-1-2 (piece 1 + piece 2: kick 1, 3, 3&). Safe to run twice."""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
X = d['exercises']
if not any(e['id'] == 'g44-1-2' for e in X):
    i = next(k for k, e in enumerate(X) if e['id'] == 'g44-1-1') + 1
    X.insert(i, {"id": "g44-1-2", "cat": "temel", "level": 1, "ts": "4/4", "sub": 2, "bpm": 80, "goal": 120,
      "title": T("Parça 1 + parça 2", "Stuk 1 + stuk 2", "Piece 1 + piece 2"),
      "tip": T("1–2’de parça 1, 3–4’te parça 2: kick 1 · 3 · 3&. Önce iki parçayı ayrı ayrı döngüde çal, sonra birleştir. 21 Guns, Clint Eastwood ve Like a Stone bu beat’le çalınır.",
               "Op 1–2 stuk 1, op 3–4 stuk 2: kick op 1 · 3 · 3&. Speel eerst beide stukken los in een lus, dan samen. 21 Guns, Clint Eastwood en Like a Stone speel je met deze beat.",
               "Piece 1 on 1–2, piece 2 on 3–4: kick on 1 · 3 · 3&. First loop each piece on its own, then join them. 21 Guns, Clint Eastwood and Like a Stone are played with this beat."),
      "lines": [{"bars": [{"HH": "xxxxxxxx", "SN": "--x---x-", "BD": "x---xx--"}, {"HH": "xxxxxxxx", "SN": "--x---x-", "BD": "x---xx--"}]}]})
    t = next(t for t in d['topics'] if t['id'] == 'groove24')
    k = [s['ex'] for s in t['steps']].index('g44-1-1') + 1
    t['steps'].insert(k, {"ex": "g44-1-2"})
e = lambda *ids: [{"e": i} for i in ids]
S = [
 dict(title=T("İlk beat’in, şarkıyla", "Je eerste beat, met een nummer", "Your first beat, with a song"),
      note=T("Önce sadece eller: hi-hat sekizlik, trampet 2’de. Sonra kick 1 ve 3’te: rock beat. Hedef: bu beat’le bir şarkı çalmak.",
             "Eerst alleen handen: hi-hat in achtsten, snare op 2. Dan de kick op 1 en 3: de rockbeat. Doel: met deze beat een nummer spelen.",
             "Hands only first: eighths on the hi-hat, snare on 2. Then the kick on 1 and 3: the rock beat. Goal: play a song with this beat."),
      read=["oturus", "baget-tutusu", "nota-okuma"], song=["bj-beat-a", "blok-the-reason-11"], items=e("g24-8", "beat-a")),
 dict(title=T("Aynı beat, yeni şarkı", "Dezelfde beat, een nieuw nummer", "Same beat, new song"),
      note=T("Rock beat, ikinci ölçüde bir kick fazla. Okumaya dörtlüklerle, tekniğe tek vuruşlarla başla.",
             "De rockbeat, in de tweede maat één kick extra. Begin met lezen in kwarten en met enkele slagen.",
             "The rock beat with one extra kick in the second bar. Start reading with quarter notes and technique with single strokes."),
      read=["nota-degerleri", "bas-davul-teknigi"], song=["vultures"], items=e("oku-1-1", "rud-tek-4")),
 dict(title=T("Kick 3’ün “ve”sinde", "Kick op 3-en", "Kick on the “and” of 3"),
      note=T("Kick’e bir nota ekle: 1, 3 ve 3&. Bu beat’le Clint Eastwood ve Like a Stone baştan sona çalınıyor.",
             "Eén noot erbij in de kick: 1, 3 en 3&. Met deze beat speel je Clint Eastwood en Like a Stone van begin tot eind.",
             "Add one note to the kick: 1, 3 and 3&. With this beat you can play Clint Eastwood and Like a Stone from start to finish."),
      song=["blok-21-guns-12", "clint-eastwood", "like-a-stone"], items=e("g44-1-2", "oku-1-2")),
 dict(title=T("Kick 2’nin “ve”sinde", "Kick op 2-en", "Kick on the “and” of 2"),
      note=T("Kick 3’ten önceye kayar: 1 ve 2&. Okumada ikilik ve birlik notalar.",
             "De kick schuift naar vóór 3: 1 en 2&. Bij lezen halve en hele noten.",
             "The kick moves to just before 3: 1 and 2&. In reading: half and whole notes."),
      song=["blok-sunflower-38", "blok-livin-on-a-prayer-31"], items=e("kick-and-2", "oku-2-1")),
 dict(title=T("İlk atak, ilk tam şarkı", "Eerste fill, eerste hele nummer", "First fill, first full song"),
      note=T("Bölüm sonlarında 3 & 4 &’te dört sekizlik. Okumada sekizlikler. İlk tam şarkın: The Reason.",
             "Aan het eind van een deel vier achtsten op 3 & 4 &. Bij lezen achtsten. Je eerste hele nummer: The Reason.",
             "At the end of a section, four eighths on 3 & 4 &. In reading: eighth notes. Your first full song: The Reason."),
      song=["the-reason"], items=e("first-fill", "oku-3-1")),
 dict(title=T("Kendi groove’unu kur", "Bouw je eigen groove", "Build your own groove"),
      note=T("İki vuruşluk parçaları birleştir. Radioactive’de kick 1, 2&, 3 ve 4&.",
             "Combineer de stukken van twee tellen. In Radioactive: kick op 1, 2&, 3 en 4&.",
             "Combine the two-beat pieces. In Radioactive: kick on 1, 2&, 3 and 4&."),
      song=["blok-radioactive-3313", "radioactive"], items=e("groove-builder", "oku-3-2")),
 dict(title=T("Şarkının haritası: tekrar ve volta", "De kaart van het nummer: herhaling en volta", "The song’s map: repeats and voltas"),
      note=T("Notada geri dönmek: tekrar işaretleri ve 1.–2. son. Sunflower’ın notası bunlarla yazılı.",
             "Terug in de noten: herhalingstekens en 1e en 2e eind. De noten van Sunflower staan zo geschreven.",
             "Going back in the music: repeat signs and 1st and 2nd endings. Sunflower’s chart is written with them."),
      song=["sunflower"], items=e("isaret-tekrar", "isaret-volta")),
 dict(title=T("Kick’te yeni yerler, sekizlik sus", "Nieuwe plekken voor de kick, achtste rusten", "New kick spots, eighth rests"),
      note=T("Kick 1, 2&, 3 ve 4&. Okumada sekizlik suslar. Livin’ on a Prayer baştan sona.",
             "Kick op 1, 2&, 3 en 4&. Bij lezen achtste rusten. Livin’ on a Prayer van begin tot eind.",
             "Kick on 1, 2&, 3 and 4&. In reading: eighth rests. Livin’ on a Prayer from start to finish."),
      song=["livin-on-a-prayer"], items=e("beat-c", "oku-4-1")),
 dict(title=T("Açık hi-hat, kick “ve”de", "Open hi-hat, kick op en", "Open hi-hat, kick on the and"),
      note=T("Hi-hat’i 4&’te aç, 1’de ayakla kapat. Roxanne’de kick 1’in “ve”sinde.",
             "Open de hi-hat op 4& en sluit hem op 1 met je voet. In Roxanne staat de kick op 1-en.",
             "Open the hi-hat on 4& and close it with your foot on 1. In Roxanne the kick is on the “and” of 1."),
      read=["acik-hh"], song=["roxanne-verse"], items=e("ohh-1", "kick-1and")),
 dict(title=T("Her vuruşta üç: 12/8 ve 6/8", "Drie per tel: 12/8 en 6/8", "Three per beat: 12/8 and 6/8"),
      note=T("Vuruşlar üçe bölünür. Blues baladı ya da Metallica: birini seç.",
             "De tellen worden in drieën verdeeld. Een bluesballad of Metallica: kies er een.",
             "The beats split into three. A blues ballad or Metallica: pick one."),
      read=["olcu-isaretleri"], song=["blind-128", "nem-68"], items=e("bb-128", "oku-12-1")),
 dict(title=T("Onaltılıklar", "Zestienden", "Sixteenth notes"),
      note=T("Hi-hat’te ve okumada onaltılıklar. Creep’te kick 3’ten hemen önce bir onaltılıkta.",
             "Zestienden op de hi-hat en bij lezen. In Creep staat de kick een zestiende vóór 3.",
             "Sixteenths on the hi-hat and in reading. In Creep the kick lands one sixteenth before 3."),
      song=["kick-pop"], items=e("hh16-1", "oku-8-1")),
 dict(title=T("16’lık atak", "Zestiende fills", "Sixteenth-note fills"),
      note=T("Trampetten tomlara onaltılık atak ve çift vuruş. Boulevard of Broken Dreams baştan sona.",
             "Een zestiende fill van snare naar toms en dubbele slagen. Boulevard of Broken Dreams van begin tot eind.",
             "A sixteenth-note fill from snare to toms, and double strokes. Boulevard of Broken Dreams from start to finish."),
      song=["boulevard"], items=e("fill-16-toms", "double-stroke")),
 dict(title=T("Flam ve paradiddle: 21 Guns", "Flam en paradiddle: 21 Guns", "Flam and paradiddle: 21 Guns"),
      note=T("21 Guns’ın ataklarında ikisi de var.", "Je hoort ze allebei in de fills van 21 Guns.", "Both are in the fills of 21 Guns."),
      song=["21-guns"], items=e("rud-flam", "paradiddle")),
 dict(title=T("Senkop", "Syncope", "Syncopation"),
      note=T("Trampet ve kick vuruşların arasına kayar. Red Hot Chili Peppers’tan birini seç. Buradan sonra “Okumayı geliştir” ve “Groove’u geliştir” yolları.",
             "Snare en kick schuiven tussen de tellen. Kies er een van de Red Hot Chili Peppers. Daarna de routes “Beter lezen” en “Betere grooves”.",
             "Snare and kick move between the beats. Pick one by the Red Hot Chili Peppers. After this: the “Better reading” and “Better grooves” paths."),
      song=["senkop-3", "senkop-4", "cant-stop-rhcp"], items=e("senkop-1", "oku-6-1")),
]
ids = {x['id'] for x in X}
for st in S:
    for i in st['song'] + [x['e'] for x in st['items']]: assert i in ids, i
    assert len(st['items']) <= 2
base = next(p for p in d['paths']['pro'] if p['id'] == 'baslangic')
d['paths']['pro2'] = [{"id": "baslangic2", "replaces": "baslangic", "title": base['title'],
  "desc": T("Her adım bir şarkıyla başlar: şarkını seç, sonra onun için gereken beat’i ve kısa bir okuma ya da teknik çalış.",
            "Elke stap begint met een nummer: kies je nummer en oefen dan de beat die je ervoor nodig hebt, plus wat lezen of techniek.",
            "Every step starts with a song: pick your song, then practise the beat it needs and a little reading or technique."),
  "steps": S}]
# placeholders until Alper's 10 "super simple beginner songs" arrive
d['paths']['firstSongs'] = ["bj-beat-a", "blok-the-reason-11", "vultures", "blok-21-guns-12", "clint-eastwood",
                            "blok-sunflower-38", "blok-livin-on-a-prayer-31", "the-reason", "blok-radioactive-3313", "roxanne-verse"]
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', len(S), 'steps')
