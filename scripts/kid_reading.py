"""Writes the children's reading path (paths.kidread, exercises kr-*) into exercises.json.
One new thing per step: look at an example and count it, then read new rhythms made from what the child knows.
Run from the repo root: python3 scripts/kid_reading.py"""
import json
P='exercises.json'
d=json.load(open(P))
def T(tr,nl,en): return {"tr":tr,"nl":nl,"en":en}
E=[e for e in d['exercises'] if not e['id'].startswith('kr-')]

TIP_EX=T('Önce dinle: çal tuşuna bas, notayı gözünle takip et. Sonra sayıları yüksek sesle söyle, sonra alkışla, en son trampette çal.',
 'Eerst luisteren: druk op play en volg de noten met je ogen. Zeg dan de tellen hardop, klap daarna, en speel het als laatste op de snare.',
 'Listen first: press play and follow the notes with your eyes. Then say the counts out loud, then clap, and last play it on the snare.')
TIP_RD=T('Her “↻ Yeni ritim”de yeni bir ritim gelir. Çalmadan önce bir kez sayarak oku. Zor gelirse tempoyu düşür; 4 kez hatasız çalınca yıldızını al.',
 'Bij elke “↻ Nieuw ritme” komt er een nieuw ritme. Lees het één keer hardop tellend voordat je speelt. Is het moeilijk, zet het tempo lager; speel je het 4 keer foutloos, pak dan je ster.',
 'Every “↻ New rhythm” gives a new rhythm. Read it once while counting before you play. If it’s hard, slow it down; play it 4 times without mistakes and take your star.')
TIP_TEST=T('Sınav: öğrendiğin her şey karışık. Önce bütün ritmi sayarak oku, sonra çal.',
 'Toets: alles wat je geleerd hebt door elkaar. Lees eerst het hele ritme tellend, speel het dan.',
 'Test: everything you have learned, mixed. First read the whole rhythm while counting, then play it.')
EX_T=T('Örnek: dinle ve say','Voorbeeld: luister en tel','Example: listen and count')
RD_T=T('Oku ve çal','Lees en speel','Read and play')

steps=[];exs=[]
def ex_fixed(n,bars,sub,bpm=60):
    exs.append({"id":"kr-%d-ex"%n,"cat":"_kid","notation":"read","level":1,"ts":"4/4","sub":sub,"bpm":bpm,"goal":bpm+20,
                "title":EX_T,"tip":TIP_EX,"lines":[{"bars":[{"SN":b} for b in bars]}]})
    return {"ex":"kr-%d-ex"%n}
def ex_read(n,preset,fnew,nb=4,bpm=60,test=False,suf='rd'):
    exs.append({"id":"kr-%d-%s"%(n,suf),"cat":"_kid","builder":"rhythm","level":1,"ts":"4/4","bpm":bpm,"goal":bpm+20,"nb":nb,
                "preset":preset,"fnew":fnew,"title":T('Sınav','Toets','Test') if test else RD_T,"tip":TIP_TEST if test else TIP_RD})
    return {"ex":"kr-%d-%s"%(n,suf)}
def step(n,title,desc,dur,say,items):
    s={"id":"r%d"%n,"title":title,"desc":desc,"items":items}
    if dur: s["dur"]=dur
    if say: s["say"]=say
    steps.append(s)

step(1,T('Dörtlük nota','Kwartnoot','Quarter note'),
 T('Dörtlük nota 1 vuruş sürer. Her sayıda bir kez vur: 1, 2, 3, 4.','Een kwartnoot duurt 1 tel. Sla op elke tel één keer: 1, 2, 3, 4.','A quarter note lasts 1 beat. Hit once on every count: 1, 2, 3, 4.'),
 T('1 vuruş','1 tel','1 beat'),T('ta','ta','ta'),
 [ex_fixed(1,['xxxx']*4,1)])
step(2,T('Dörtlük sus','Kwartrust','Quarter rest'),
 T('Sus işaretinde çalma, ama saymaya devam et. Dörtlük sus da 1 vuruş sürer.','Bij een rust speel je niet, maar je blijft tellen. Een kwartrust duurt ook 1 tel.','At a rest you don’t play, but you keep counting. A quarter rest lasts 1 beat too.'),
 T('1 vuruş, sessiz','1 tel, stil','1 beat, silent'),T('sus','rust','rest'),
 [ex_fixed(2,['x.x.','xx.x','.x.x','xxx.'],1),ex_read(2,['q','qr'],['qr'])])
step(3,T('İkilik nota','Halve noot','Half note'),
 T('İkilik nota 2 vuruş sürer: bir kez vur, 2’ye kadar say.','Een halve noot duurt 2 tellen: sla één keer en tel tot 2.','A half note lasts 2 beats: hit once and count to 2.'),
 T('2 vuruş','2 tellen','2 beats'),T('ta-a','ta-a','ta-a'),
 [ex_fixed(3,['x-x-','xxx-','x-xx','x-x.'],1),ex_read(3,['q','qr','h'],['h'])])
step(4,T('İkilik sus','Halve rust','Half rest'),
 T('İkilik sus 2 vuruş boyunca sessiz: çalma, 2 vuruş say.','Een halve rust is 2 tellen stil: niet spelen, wel 2 tellen tellen.','A half rest is silent for 2 beats: don’t play, count 2 beats.'),
 T('2 vuruş, sessiz','2 tellen, stil','2 beats, silent'),T('sus-sus','rust-rust','rest-rest'),
 [ex_fixed(4,['x-..','..x-','xx..','..xx'],1),ex_read(4,['q','qr','h','hr'],['hr'])])
step(5,T('Birlik nota','Hele noot','Whole note'),
 T('Birlik nota 4 vuruş sürer, bütün ölçüyü doldurur: bir kez vur, 1 2 3 4 say.','Een hele noot duurt 4 tellen, de hele maat: sla één keer en tel 1 2 3 4.','A whole note lasts 4 beats, the whole bar: hit once and count 1 2 3 4.'),
 T('4 vuruş','4 tellen','4 beats'),T('ta-a-a-a','ta-a-a-a','ta-a-a-a'),
 [ex_fixed(5,['x---','xxxx','x-x-','x---'],1),ex_read(5,['q','qr','h','hr','w'],['w'])])
step(6,T('Ara sınav','Tussentoets','Checkpoint'),
 T('Şimdiye kadar öğrendiklerin karışık: dörtlük, ikilik, birlik ve suslar. 8 ölçü.','Alles tot nu toe door elkaar: kwarten, halven, hele noten en rusten. 8 maten.','Everything so far, mixed: quarters, halves, whole notes and rests. 8 bars.'),
 None,None,[ex_read(6,['q','qr','h','hr','w'],[],nb=8,test=True,suf='test')])
step(7,T('Sekizlik nota','Achtste noten','Eighth notes'),
 T('Bir vuruşta iki nota: 1 ve 2 ve 3 ve 4 ve. İkisi üstte bir çizgiyle birbirine bağlı.','Twee noten op één tel: 1 en 2 en 3 en 4 en. Ze zijn bovenaan met een balk verbonden.','Two notes in one beat: 1 and 2 and 3 and 4 and. They are joined by a beam on top.'),
 T('yarım vuruş','halve tel','half a beat'),T('ti-ti','ti-ti','ti-ti'),
 [ex_fixed(7,['x-x-x-x-','xxxxxxxx','x-xxx-xx','xxx-xxx-'],2),ex_read(7,['q','qr','h','e'],['e'])])
step(8,T('Sekizlik sus','Achtste rust','Eighth rest'),
 T('Yarım vuruş sessiz. Sayıda sus, “ve”de çal: (1) ve, (2) ve.','Een halve tel stil. Op de tel stil, op “en” spelen: (1) en, (2) en.','Half a beat of silence. Silent on the number, play on “and”: (1) and, (2) and.'),
 T('yarım vuruş, sessiz','halve tel, stil','half a beat, silent'),T('(1) ve','(1) en','(1) and'),
 [ex_fixed(8,['x-.xx-.x','.x.x.x.x','x.x.x-x-','xx.xx-.x'],2),ex_read(8,['q','qr','e','er'],['er'])])
step(9,T('Onaltılık nota','Zestiende noten','Sixteenth notes'),
 T('Bir vuruşta dört nota: 1 e ve a. Üstte iki çizgiyle bağlı.','Vier noten op één tel: 1 e en a. Ze zijn verbonden met twee balken.','Four notes in one beat: 1 e and a. They are joined by two beams.'),
 T('çeyrek vuruş','kwart tel','a quarter of a beat'),T('ti-ki-ti-ki','ti-ki-ti-ki','ti-ki-ti-ki'),
 [ex_fixed(9,['x---x---xxxxxxxx','xxxxx---xxxxx---','x-x-x-x-xxxxx---','xxxxxxxxxxxxx---'],4,bpm=50),ex_read(9,['q','qr','e','s'],['s'],bpm=50)])
step(10,T('Büyük sınav','Grote toets','Big test'),
 T('Hepsi bir arada, 8 ölçü. Önce sayarak oku, sonra çal.','Alles samen, 8 maten. Lees eerst tellend, speel daarna.','Everything together, 8 bars. Read it while counting first, then play.'),
 None,None,[ex_read(10,['q','qr','h','hr','w','e','er','s'],[],nb=8,bpm=55,test=True,suf='test')])

d['exercises']=E+exs
d['paths']['kidread']=steps
ids=[e['id'] for e in d['exercises']];assert len(ids)==len(set(ids)),'duplicate ids'
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
print(len(exs),'exercises,',len(steps),'steps')
