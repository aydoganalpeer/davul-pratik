"""Open hi-hat topic (Groove ve koordinasyon) and its lesson "Hi-hat'i açmak": the open hi-hat grooves Alper sent on 11 Dec 2026.
Eighth-note grid (sub 2). 'o' = open hi-hat (drawn with a circle); the next closed note gets a + automatically. Run from the repo root; safe to run twice."""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
SN = "--x---x-"
OC = T("“o”: hi-hat açık (vururken sol ayağını hafifçe kaldır), “+”: kapalı (ayağını tekrar bas).",
       "“o”: open hi-hat (til je linkervoet een beetje op terwijl je slaat), “+”: dicht (zet je voet weer neer).",
       "“o”: open hi-hat (lift your left foot a little as you hit), “+”: closed (press your foot down again).")
def ex(i, lv, title, tip, HH, BD, sn=SN):
    return {"id": i, "cat": "temel", "level": lv, "ts": "4/4", "sub": 2, "bpm": 60, "goal": 100, "title": title,
            "tip": {k: v + " " + OC[k] for k, v in tip.items()}, "lines": [{"bars": [{"HH": HH, "SN": sn, "BD": BD}]}]}
new = [
  {"id": "ohh-intro", "cat": "temel", "level": 1, "ts": "4/4", "sub": 2, "bpm": 60, "goal": 100,
   "title": T("Hi-hat’i açıp kapatmak", "De hi-hat openen en sluiten", "Opening and closing the hi-hat"),
   "tip": {k: v + " " + OC[k] for k, v in T(
     "Sadece hi-hat: 1. ölçüde hepsi kapalı, 2. ölçüde 4’ün “ve”sinde hi-hat açık, 1’de ayakla tekrar kapat. Açık nota bir sonraki notaya kadar çınlasın, sonra ses kesilsin.",
     "Alleen hi-hat: in maat 1 alles dicht, in maat 2 is de hi-hat open op 4-en; op 1 sluit je hem weer met je voet. De open noot klinkt door tot de volgende noot en stopt dan.",
     "Hi-hat only: in bar 1 everything is closed, in bar 2 the hi-hat is open on the “and” of 4; close it again with your foot on 1. The open note rings until the next note, then stops.").items()},
   "lines": [{"bars": [{"HH": "xxxxxxxx"}, {"HH": "xxxxxxxo"}]}]},
  ex("ohh-1", 1, T("Açık hi-hat: 4’ün “ve”sinde", "Open hi-hat op 4-en", "Open hi-hat on the “and” of 4"),
     T("Kick 1 ve 3’te, trampet 2 ve 4’te. Hi-hat 4’ün “ve”sinde açık, 1’de kick’le birlikte kapanır.",
       "Kick op 1 en 3, snare op 2 en 4. De hi-hat is open op 4-en en gaat op 1 dicht, samen met de kick.",
       "Kick on 1 and 3, snare on 2 and 4. The hi-hat is open on the “and” of 4 and closes on 1, together with the kick."),
     "xxxxxxxo", "x---x---"),
  ex("ohh-2", 1, T("Açık hi-hat: 3’ün “ve”sinde", "Open hi-hat op 3-en", "Open hi-hat on the “and” of 3"),
     T("Hi-hat 3’ün “ve”sinde açık, 4’te trampetle birlikte kapanır. Kick 1 ve 3’te.",
       "De hi-hat is open op 3-en en gaat op 4 dicht, samen met de snare. Kick op 1 en 3.",
       "The hi-hat is open on the “and” of 3 and closes on 4, together with the snare. Kick on 1 and 3."),
     "xxxxxoxx", "x---x---"),
  ex("ohh-3", 1, T("Açık hi-hat: 1’de", "Open hi-hat op 1", "Open hi-hat on 1"),
     T("Hi-hat 1’de kick’le birlikte açık, 1’in “ve”sinde kapanır. Kick 1 ve 3’te, trampet 2 ve 4’te.",
       "De hi-hat is open op 1, samen met de kick, en gaat dicht op 1-en. Kick op 1 en 3, snare op 2 en 4.",
       "The hi-hat is open on 1, together with the kick, and closes on the “and” of 1. Kick on 1 and 3, snare on 2 and 4."),
     "oxxxxxxx", "x---x---"),
  ex("ohh-kick-3", 2, T("Açık hi-hat kick’le: 3’ün “ve”si", "Open hi-hat met de kick: 3-en", "Open hi-hat with the kick: the “and” of 3"),
     T("Kick 1’de, 3’te ve 3’ün “ve”sinde; hi-hat 3’ün “ve”sinde kick’le birlikte açılır, 4’te kapanır.",
       "Kick op 1, 3 en 3-en; de hi-hat gaat open op 3-en, samen met de kick, en dicht op 4.",
       "Kick on 1, 3 and the “and” of 3; the hi-hat opens on the “and” of 3, together with the kick, and closes on 4."),
     "xxxxxoxx", "x---xx--"),
  ex("ohh-kick-2", 2, T("Açık hi-hat kick’le: 2’nin “ve”si", "Open hi-hat met de kick: 2-en", "Open hi-hat with the kick: the “and” of 2"),
     T("Kick 1’de, 2’nin “ve”sinde ve 3’te; hi-hat 2’nin “ve”sinde kick’le açılır, 3’te kick’le kapanır.",
       "Kick op 1, 2-en en 3; de hi-hat gaat open op 2-en met de kick en dicht op 3 met de kick.",
       "Kick on 1, the “and” of 2 and 3; the hi-hat opens on the “and” of 2 with the kick and closes on 3 with the kick."),
     "xxxoxxxx", "x--xx---"),
  ex("ohh-kick-4", 2, T("Açık hi-hat kick’le: 4’ün “ve”si", "Open hi-hat met de kick: 4-en", "Open hi-hat with the kick: the “and” of 4"),
     T("3’te kick yok: kick 1’de, 3’ün ve 4’ün “ve”sinde. Hi-hat 4’ün “ve”sinde kick’le açılır, 1’de kapanır.",
       "Geen kick op 3: kick op 1, 3-en en 4-en. De hi-hat gaat open op 4-en met de kick en dicht op 1.",
       "No kick on 3: kick on 1 and on the “and” of 3 and 4. The hi-hat opens on the “and” of 4 with the kick and closes on 1."),
     "xxxxxxxo", "x----x-x"),
  ex("ohh-two-13", 2, T("İki açık hi-hat: 1’in ve 3’ün “ve”si", "Twee keer open: 1-en en 3-en", "Two open notes: the “and” of 1 and 3"),
     T("Hi-hat 1’in ve 3’ün “ve”sinde açık, 2’de ve 4’te trampetle kapanır. Kick 1’de, 1’in ve 3’ün “ve”sinde.",
       "De hi-hat is open op 1-en en 3-en en gaat dicht op 2 en 4, samen met de snare. Kick op 1, 1-en en 3-en.",
       "The hi-hat is open on the “and” of 1 and 3 and closes on 2 and 4, together with the snare. Kick on 1 and the “and” of 1 and 3."),
     "xoxxxoxx", "xx---x--"),
  ex("ohh-two-34", 2, T("İki açık hi-hat: 3’ün ve 4’ün “ve”si", "Twee keer open: 3-en en 4-en", "Two open notes: the “and” of 3 and 4"),
     T("Hi-hat 3’ün “ve”sinde açık, 4’te kapanır, 4’ün “ve”sinde yine açık, 1’de kapanır. Kick 1’de, 3’te, 3’ün ve 4’ün “ve”sinde.",
       "De hi-hat is open op 3-en, dicht op 4, weer open op 4-en en dicht op 1. Kick op 1, 3, 3-en en 4-en.",
       "The hi-hat is open on the “and” of 3, closed on 4, open again on the “and” of 4 and closed on 1. Kick on 1, 3 and the “and” of 3 and 4."),
     "xxxxxoxo", "x---xx-x"),
]
E = d['exercises']; ids = [e['id'] for e in E]
at = ids.index('open-hh')
for e in new:
    if e['id'] in ids: E[ids.index(e['id'])] = e
    else: E.insert(at, e); at += 1
    ids = [x['id'] for x in E]
dk = next(e for e in E if e['id'] == 'stil-disko'); dk['easier'] = 'acik-hh'   # disco (open on every “and”) points to the lesson
steps = ["ohh-intro", "ohh-1", "open-hh", "ohh-2", "ohh-3",            # one open note
         "ohh-kick-3", "ohh-kick-2", "ohh-kick-4",                     # opening together with the kick
         "ohh-two-13", "ohh-two-34", "stil-disko"]                     # two open notes, then every “and” (disco)
topic = {"id": "acik-hh", "cat": "temel", "no": 3, "level": 1, "title": T("Açık hi-hat", "Open hi-hat", "Open hi-hat"),
  "intro": T(
    "Hi-hat’i açınca ses uzar ve çınlar; kapatınca kısa “tss” sesi geri gelir. Açmak için vururken sol ayağını hafifçe kaldırırsın, kapatmak için tekrar basarsın. Notada “o” açık, “+” kapalı demek.\nÖnce sadece hi-hat’le aç-kapa, sonra bir yerde açık hi-hat, sonra kick’le birlikte açmak, en sonda bir ölçüde iki açık ve disko. 60’ta başla, oturunca tempoyu artır.",
    "Als je de hi-hat opent, klinkt hij lang door; als je hem sluit, komt de korte “tss” terug. Om te openen til je je linkervoet een beetje op terwijl je slaat, om te sluiten zet je hem weer neer. In de noten betekent “o” open en “+” dicht.\nEerst openen en sluiten met alleen de hi-hat, dan één open noot, dan openen samen met de kick, tot slot twee open noten per maat en disco. Begin op 60 en verhoog het tempo als het goed zit.",
    "When you open the hi-hat it rings long; when you close it, the short “tss” comes back. To open it you lift your left foot a little as you hit, to close it you press it down again. In the chart, “o” means open and “+” means closed.\nFirst open and close with just the hi-hat, then one open note, then opening together with the kick, and finally two open notes per bar and disco. Start at 60 and raise the tempo once it sits."),
  "theory": "acik-hh",
  "steps": [{"ex": s} for s in steps], "tags": "open hi-hat açık hi-hat open hihat disco disko o +"}
TP = d['topics']; tids = [t['id'] for t in TP]
if 'acik-hh' not in tids:
    for t in TP:
        if t.get('cat') == 'temel' and t.get('no', 0) >= 3: t['no'] += 1
    TP.insert(tids.index('offbeat') + 1, topic)
else: topic['no'] = TP[tids.index('acik-hh')]['no']; TP[tids.index('acik-hh')] = topic  # keep its place
assert all(any(e['id'] == s for e in E) for s in steps)
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', sorted((t['no'], t['id']) for t in TP if t.get('cat') == 'temel'))
TH = json.load(open('theory.json'))
X = lambda bars, cap: {"t": "ex", "cap": cap, "ex": {"ts": "4/4", "sub": 2, "bpm": 60, "lines": [{"bars": bars}]}}
lesson = {"id": "acik-hh", "title": T("Hi-hat’i açmak", "De hi-hat openen", "Opening the hi-hat"),
  "intro": T("“o” aç, “+” kapat.", "“o” open, “+” dicht.", "“o” open, “+” closed."),
  "blocks": [
    {"t": "p", "text": T("Hi-hat iki zilden oluşur. Sol ayağın pedala basılıyken ziller kapalıdır: kısa, kuru bir “tss”. Ayağını hafifçe kaldırınca ziller birbirinden ayrılır ve vuruş uzun çınlar: açık hi-hat.",
                         "Een hi-hat bestaat uit twee bekkens. Zolang je linkervoet het pedaal indrukt, zijn ze dicht: een korte, droge “tss”. Til je je voet een beetje op, dan gaan de bekkens uit elkaar en klinkt de slag lang door: de open hi-hat.",
                         "A hi-hat is two cymbals. While your left foot presses the pedal they are closed: a short, dry “tss”. Lift your foot a little and the cymbals come apart, so the hit rings long: the open hi-hat.")},
    {"t": "ul", "items": T(
      ["“o” = açık: vurduğun anda topuğunu ya da ayak ucunu biraz kaldır. Çok değil, 1–2 cm yeter.", "“+” = kapalı: bir sonraki notada ayağını tekrar bas; ses tam o anda kesilsin.", "Açık nota bir sonraki notaya kadar çınlar. Kapatma, bir sonraki vuruşla aynı anda olmalı: ne erken ne geç.", "Groove’un geri kalanı (kick ve trampet) hiç değişmeden devam eder."],
      ["“o” = open: til je hiel of je tenen een beetje op op het moment dat je slaat. Niet veel, 1–2 cm is genoeg.", "“+” = dicht: zet je voet bij de volgende noot weer neer; de klank stopt precies dan.", "De open noot klinkt door tot de volgende noot. Het sluiten valt samen met die volgende slag: niet te vroeg, niet te laat.", "De rest van de groove (kick en snare) loopt gewoon door."],
      ["“o” = open: lift your heel or toes a little at the moment you hit. Not much, 1–2 cm is enough.", "“+” = closed: press your foot down again on the next note; the sound stops right then.", "The open note rings until the next note. Closing happens together with that next hit: not early, not late.", "The rest of the groove (kick and snare) carries on unchanged."])},
    X([{"HH": "xxxxxxxx"}], T("Önce hepsi kapalı.", "Eerst alles dicht.", "First everything closed.")),
    X([{"HH": "xxxxxxxo"}], T("4’ün “ve”sinde aç, 1’de kapat.", "Open op 4-en, dicht op 1.", "Open on the “and” of 4, close on 1.")),
    X([{"HH": "xxxxxxxo", "SN": SN, "BD": "x---x---"}], T("Aynısı groove’la: kick 1 ve 3’te, trampet 2 ve 4’te.", "Hetzelfde met de groove: kick op 1 en 3, snare op 2 en 4.", "The same with the groove: kick on 1 and 3, snare on 2 and 4.")),
    {"t": "p", "text": T("Sonra açık nota başka yerlere gelir, kick’le aynı anda açılır, bir ölçüde iki kez açılır. En sonda diskoda her “ve”de açık, her vuruşta kapalı. Bütün groove’lar kolaydan zora “Groove ve koordinasyon → Açık hi-hat” konusunda.",
                         "Daarna komt de open noot op andere plekken, gaat hij open samen met de kick en twee keer per maat. Tot slot disco: open op elke “en”, dicht op elke tel. Alle grooves van makkelijk naar moeilijk staan in het onderwerp “Groove en coördinatie → Open hi-hat”.",
                         "Then the open note moves to other places, opens together with the kick, and opens twice in a bar. Finally disco: open on every “and”, closed on every beat. All the grooves, easy to hard, are in the “Groove and coordination → Open hi-hat” topic.")},
    {"t": "h", "text": T("Çalmaya başla", "Begin met spelen", "Start playing")},
    {"t": "songs", "items": ["ohh-intro", "ohh-1", "ohh-kick-3", "stil-disko"]},
  ]}
L = TH['lessons']; lids = [l['id'] for l in L]
if 'acik-hh' in lids: L[lids.index('acik-hh')] = lesson
else: L.insert(lids.index('shuffle'), lesson)
json.dump(TH, open('theory.json', 'w'), ensure_ascii=False, indent=1)
