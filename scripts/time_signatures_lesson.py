"""Theory lesson "Ölçü işaretleri" (time signatures: 4/4, 3/4, 6/8, 12/8), after "Suslar ve noktalı notalar" (Alper, 12 Dec 2026:
the 12/8 groove has no easier version, so "Zor mu geldi?" sends to a lesson on how bars are counted).
Run from the repo root: python3 scripts/time_signatures_lesson.py   (safe to run twice), then python3 scripts/easier.py"""
import json
P = 'theory.json'
th = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
p = lambda *a: {"t": "p", "text": T(*a)}
hd = lambda *a: {"t": "h", "text": T(*a)}
ex = lambda cap, ts, sub, bars, bpm=60: {"t": "ex", "cap": cap, "ex": {"ts": ts, "sub": sub, "bpm": bpm, "lines": [{"bars": bars}]}}
L = {
 "id": "olcu-isaretleri",
 "title": T("Ölçü işaretleri: 4/4, 3/4, 6/8, 12/8", "Maatsoorten: 4/4, 3/4, 6/8, 12/8", "Time signatures: 4/4, 3/4, 6/8, 12/8"),
 "intro": T("Notanın başındaki iki sayı ne söyler, ölçü nasıl sayılır?", "Wat zeggen de twee getallen aan het begin, en hoe tel je de maat?", "What do the two numbers at the start tell you, and how do you count the bar?"),
 "blocks": [
  p("Notanın başında üst üste iki sayı durur: ölçü işareti. Üstteki sayı bir ölçüde kaç vuruş olduğunu, alttaki sayı hangi notanın bir vuruş sayıldığını söyler: 4 dörtlük nota, 8 sekizlik nota demek.",
    "Aan het begin staan twee getallen boven elkaar: de maatsoort. Het bovenste getal zegt hoeveel tellen er in een maat zitten, het onderste welke noot als één tel geldt: 4 is een kwartnoot, 8 een achtste noot.",
    "At the start of the music there are two numbers stacked: the time signature. The top number says how many beats there are in a bar, the bottom one which note counts as one beat: 4 means a quarter note, 8 an eighth note."),
  hd("4/4 ve 3/4", "4/4 en 3/4", "4/4 and 3/4"),
  p("4/4: her ölçüde dört dörtlük. En çok kullanılan ölçü; pop ve rock şarkılarının çoğu 4/4’tür. Say: “1 2 3 4”, sonra yeni ölçü yine 1’den başlar.",
    "4/4: vier kwarten per maat. De meest gebruikte maatsoort; de meeste pop- en rocknummers staan in 4/4. Tel: “1 2 3 4”, en de nieuwe maat begint weer bij 1.",
    "4/4: four quarter notes in every bar. The most common time signature; most pop and rock songs are in 4/4. Count “1 2 3 4”, then the next bar starts again at 1."),
  ex(T("4/4: dört vuruş. Say: 1 2 3 4.", "4/4: vier tellen. Tel: 1 2 3 4.", "4/4: four beats. Count: 1 2 3 4."), "4/4", 1, [{"HH": "xxxx", "BD": "x---"}, {"HH": "xxxx", "BD": "x---"}]),
  p("3/4: her ölçüde üç dörtlük, vals ölçüsü. Say: “1 2 3”. Ağırlık 1’de: “BİR iki üç, BİR iki üç”.",
    "3/4: drie kwarten per maat, de maat van de wals. Tel: “1 2 3”. Het gewicht ligt op 1: “EEN twee drie, EEN twee drie”.",
    "3/4: three quarter notes in every bar, the waltz. Count “1 2 3”. The weight is on 1: “ONE two three, ONE two three”."),
  ex(T("3/4: üç vuruş. Say: 1 2 3.", "3/4: drie tellen. Tel: 1 2 3.", "3/4: three beats. Count: 1 2 3."), "3/4", 1, [{"HH": "xxx", "BD": "x--"}, {"HH": "xxx", "BD": "x--"}]),
  hd("6/8 ve 12/8: üçerli gruplar", "6/8 en 12/8: groepjes van drie", "6/8 and 12/8: groups of three"),
  p("Alttaki sayı 8 olunca birim sekizlik notadır. 6/8’de bir ölçüde altı sekizlik var, ama onları tek tek saymayız: üçerli iki grup halinde hissederiz. Yani ölçüde iki büyük vuruş var ve her büyük vuruş üç sekizlik (bir noktalı dörtlük) sürer. Say: “1 & a 2 & a” ya da “1 2 3 4 5 6” (vurgu 1’de ve 4’te).",
    "Staat er onderaan een 8, dan is de eenheid de achtste noot. In 6/8 zitten zes achtsten in een maat, maar die tellen we niet los: we voelen ze als twee groepjes van drie. De maat heeft dus twee grote tellen, en elke grote tel duurt drie achtsten (een gepunteerde kwart). Tel: “1 & a 2 & a” of “1 2 3 4 5 6” (accent op 1 en 4).",
    "When the bottom number is 8, the unit is the eighth note. In 6/8 a bar has six eighths, but we don’t count them one by one: we feel them as two groups of three. So the bar has two big beats, and each big beat lasts three eighths (a dotted quarter). Count “1 & a 2 & a” or “1 2 3 4 5 6” (accent on 1 and 4)."),
  ex(T("6/8: altı sekizlik, iki büyük vuruş. Vurgular grupların başında.", "6/8: zes achtsten, twee grote tellen. De accenten staan aan het begin van elk groepje.", "6/8: six eighths, two big beats. The accents mark the start of each group."), "6/8", 3, [{"HH": "XxxXxx", "BD": "x-----"}, {"HH": "XxxXxx", "BD": "x-----"}], 50),
  p("12/8 aynı mantık, dört büyük vuruşla: on iki sekizlik, üçerli dört grup. Kulağa her vuruşu triplete bölünmüş bir 4/4 gibi gelir (bkz. “Üçlemeler ve shuffle”), ama triplet işareti yazmaya gerek kalmaz. Say: “1 & a 2 & a 3 & a 4 & a”. Blues ve yavaş soul şarkılarında çok sık.",
    "12/8 werkt hetzelfde, met vier grote tellen: twaalf achtsten, vier groepjes van drie. Het klinkt als een 4/4 waarin elke tel in een triool is verdeeld (zie “Triolen en shuffle”), maar je hoeft geen triooltekens te schrijven. Tel: “1 & a 2 & a 3 & a 4 & a”. Heel gewoon in blues en trage soul.",
    "12/8 works the same way with four big beats: twelve eighths, four groups of three. It sounds like a 4/4 bar with every beat split into a triplet (see “Triplets and the shuffle”), but there’s no need to write triplet brackets. Count “1 & a 2 & a 3 & a 4 & a”. Very common in blues and slow soul."),
  ex(T("12/8: on iki sekizlik, dört büyük vuruş.", "12/8: twaalf achtsten, vier grote tellen.", "12/8: twelve eighths, four big beats."), "12/8", 3, [{"HH": "XxxXxxXxxXxx", "BD": "x-----x-----"}], 50),
  ex(T("12/8 groove: hi-hat’te on iki sekizlik, kick 1 ve 3’te, trampet 2 ve 4’te. 4/4’teki temel beat’in üçlü hali.", "12/8-groove: twaalf achtsten op de hi-hat, kick op 1 en 3, snare op 2 en 4. De basisbeat uit 4/4, maar in drieën.", "12/8 groove: twelve eighths on the hi-hat, kick on 1 and 3, snare on 2 and 4. The basic 4/4 beat, in threes."), "12/8", 3, [{"HH": "xxxxxxxxxxxx", "SN": "---x-----x--", "BD": "x-----x-----"}], 50),
  p("Tempo: 6/8 ve 12/8’de uygulamadaki tempo büyük vuruşu sayar (noktalı dörtlük). Tempo 60 ise her saniyede bir büyük vuruş, yani üç sekizlik gelir. Önce yavaş başla ve grupları yüksek sesle say.",
    "Tempo: in 6/8 en 12/8 telt het tempo in de app de grote tel (gepunteerde kwart). Bij tempo 60 komt er elke seconde één grote tel, dus drie achtsten. Begin langzaam en tel de groepjes hardop.",
    "Tempo: in 6/8 and 12/8 the tempo in the app counts the big beat (dotted quarter). At tempo 60 there’s one big beat every second, so three eighths. Start slowly and count the groups out loud."),
  hd("Çalmaya başla", "Begin met spelen", "Start playing"),
  {"t": "songs", "items": ["bb-68", "nem-68", "bb-128", "blind-128"]},
 ]}
th['lessons'] = [x for x in th['lessons'] if x['id'] != L['id']]
i = [x['id'] for x in th['lessons']].index('sus-noktali') + 1
th['lessons'].insert(i, L)
json.dump(th, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', [x['id'] for x in th['lessons']])
