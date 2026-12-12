"""Sıfırdan başlayanlar (12 Dec 2026, Alper's voice notes):
- step 1 gets the first rhythm: the 2/4 hands-only part (hi-hat four eighths, snare on 2) = g24-8
- 21 Guns moves from step 6 to the end of step 14: it has flams, open hi-hat and sixteenth fills the student hasn't learned
  by step 6; the flam comes into step 12 (with doubles and the paradiddle), sixteenths are step 14.
Steps are not added or removed, so saved progress (dp.pdone, by step number) stays valid. Safe to run twice."""
import json
P = 'exercises.json'
d = json.load(open(P))
S = d['paths']['pro'][0]['steps']
assert S[0]['title']['tr'].startswith('İlk ders')
def drop(i):
    for st in S: st['items'] = [x for x in st['items'] if x.get('e') != i]
for i in ['g24-8', '21-guns', 'rud-flam']: drop(i)
S[0]['items'].insert([x.get('e') for x in S[0]['items']].index('rud-tek-4') + 1, {"e": "g24-8"})
S[0]['title'] = {"tr": "İlk ders: oturuş, tutuş, dörtlükler, ilk ritim", "nl": "Eerste les: zitten, vasthouden, kwarten, eerste ritme", "en": "First lesson: posture, grip, quarter notes, first beat"}
S[11]['items'].insert([x.get('e') for x in S[11]['items']].index('paradiddle') + 1, {"e": "rud-flam"})
S[11]['title'] = {"tr": "Çift vuruş, paradiddle, flam, açık hi-hat", "nl": "Dubbele slagen, paradiddle, flam, open hi-hat", "en": "Doubles, paradiddle, flam, open hi-hat"}
S[13]['items'].append({"e": "21-guns"})
S[0]['note'] = {"tr": "Sete doğru otur, bageti tut, trampette dörtlük vur ve oku. Sonra ilk ritmin: sadece eller, hi-hat’te dört sekizlik, trampet 2’de.",
                "nl": "Zit goed aan het drumstel, houd de stokken goed vast, speel en lees kwarten op de snare. Dan je eerste ritme: alleen handen, vier achtsten op de hi-hat, snare op 2.",
                "en": "Sit at the kit, hold the sticks, play and read quarter notes on the snare. Then your first beat: hands only, four eighths on the hi-hat, snare on 2."}
S[11]['note'] = {"tr": "Üç yeni rudiment (flam da var) ve hi-hat’i açıp kapamak.", "nl": "Drie nieuwe rudimenten (ook de flam) en de hi-hat open en dicht.", "en": "Three new rudiments (the flam too) and opening and closing the hi-hat."}
S[13]['note'] = {"tr": "Onaltılık okuma, 16’lık hi-hat ve ilk 16’lık atak; en sonda 21 Guns (flam, açık hi-hat ve 16’lık ataklarla). Buradan sonra “Okumayı geliştir” ve “Groove’u geliştir” yolları.",
                 "nl": "Zestienden lezen, zestienden op de hi-hat en de eerste zestiende fill; als laatste 21 Guns (met flams, open hi-hat en zestiende fills). Daarna de routes “Beter lezen” en “Betere grooves”.",
                 "en": "Reading sixteenths, sixteenth-note hi-hat and the first sixteenth-note fill; last of all 21 Guns (with flams, open hi-hat and sixteenth-note fills). After this: the “Better reading” and “Better grooves” paths."}
S[3]['note'] = {"tr": "Vultures’ın groove’u, sonra okuma sınavları.", "nl": "De groove van Vultures, daarna de leestoetsen.", "en": "The Vultures groove, then the reading tests."}  # Seven Nation Army was removed
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
for n in (1, 6, 12, 14): print(n, S[n - 1]['title']['tr'], [x.get('e') or x.get('t') or x.get('d') for x in S[n - 1]['items']])
