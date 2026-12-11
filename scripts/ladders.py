"""Parallel ladders (11 Dec 2026, Alper): each area has its own easy-to-hard ladder and a student stands on a
different step on each. Alper's homework lists move the steps. Built from the topics in their order, so run
this again after topics change. Run from the repo root: python3 scripts/ladders.py"""
import json
P = 'exercises.json'
d = json.load(open(P))
T = lambda tr, nl, en: {"tr": tr, "nl": nl, "en": en}
E = {e['id']: e for e in d['exercises']}
TP = {t['id']: t for t in d['topics']}
SONG_BEATS = ['seven-nation-army', 'vultures', 'cant-stop-rhcp']   # played with the song: they live on the songs ladder
SONGS = ['seven-nation-army', '21-guns', 'the-reason', 'clint-eastwood', 'vultures', 'like-a-stone', 'boulevard',
         'sunflower', 'radioactive', 'cant-stop-rhcp', 'livin-on-a-prayer']

def topic_group(tid, skip=()):
    t = TP[tid]
    ids = [s['ex'] for s in t['steps']] + ([t['test']] if t.get('test') else [])
    return {"topic": tid, "steps": [i for i in ids if i in E and i not in skip]}

def dedupe(groups):
    seen = set()
    for g in groups:
        g['steps'] = [i for i in g['steps'] if not (i in seen or seen.add(i))]
    return [g for g in groups if g['steps']]

cat_topics = lambda c: [t['id'] for t in sorted((t for t in d['topics'] if t['cat'] == c), key=lambda t: t.get('no', 0))]
ladders = [
  {"id": "okuma", "title": T("Okuma", "Lezen", "Reading"),
   "desc": T("Trampet notası okuma: dörtlükten onaltılık triplete ve süslemelere.", "Noten lezen op de snare: van kwarten tot zestiende triolen en versieringen.", "Reading snare notation: from quarter notes to sixteenth triplets and ornaments."),
   "groups": dedupe([topic_group(t) for t in cat_topics('okuma')])},
  {"id": "groove", "title": T("Groove", "Groove", "Groove"),
   "desc": T("Temel beat'ten off-beat'e, açık hi-hat'e, onaltılıklara, shuffle'a ve aksak ölçülere.", "Van de basisbeat naar off-beat, open hi-hat, zestienden, shuffle en oneven maatsoorten.", "From the basic beat to off-beat, open hi-hat, sixteenths, shuffle and odd time."),
   "groups": dedupe([topic_group(t, SONG_BEATS) for t in cat_topics('temel')] + [topic_group('stiller')])},
  {"id": "atak", "title": T("Atak", "Fills", "Fills"),
   "desc": T("İlk atağından 8'lik ve 16'lık kombinasyonlara, tomlara.", "Van je eerste fill naar combinaties van achtsten en zestienden, over de toms.", "From your first fill to eighth and sixteenth combinations, around the toms."),
   "groups": [{"title": T("Ataklar", "Fills", "Fills"),
               "steps": [e['id'] for e in sorted((e for e in d['exercises'] if e.get('cat') == 'atak'), key=lambda e: (e.get('level', 1), ['first-fill', 'form-builder', 'atak-calisma'].index(e['id']) if e['id'] in ['first-fill', 'form-builder', 'atak-calisma'] else 9))]}]},
  {"id": "teknik", "title": T("Teknik", "Techniek", "Technique"),
   "desc": T("Rudimentler: tek vuruş, rulo, paradiddle, flam, drag, ratamacue ve 26 temel rudiment.", "Rudiments: single strokes, rolls, paradiddles, flams, drags, ratamacues en de 26 basisrudiments.", "Rudiments: single strokes, rolls, paradiddles, flams, drags, ratamacues and the 26 standard rudiments."),
   "groups": dedupe([topic_group(t) for t in cat_topics('rudiment')])},
  {"id": "sarki", "title": T("Şarkılar", "Nummers", "Songs"),
   "desc": T("Şarkıyla çalınan beat'ler ve tam şarkılar, kolaydan zora.", "Beats en hele nummers om mee te spelen, van makkelijk naar moeilijk.", "Beats and whole songs to play along with, from easy to hard."),
   "groups": [{"title": T("Şarkılar", "Nummers", "Songs"), "steps": [i for i in SONGS if i in E]}]},
]
missing = [i for L in ladders for g in L['groups'] for i in g['steps'] if i not in E]
assert not missing, missing
d['ladders'] = ladders
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
for L in ladders: print(L['id'], sum(len(g['steps']) for g in L['groups']), 'steps,', len(L['groups']), 'groups')
