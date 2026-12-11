"""Children's songs: official album audio, bar maps measured from the audio (11 Dec 2026, built-in browser),
the looped section (clip = start of the song to the end of the first chorus) and level 5: the song's sections
(intro, verse, pre-chorus, chorus) with a crash at each new section and a short fill (3 & 4 &) in its last bar.
Section starts come from the audio map plus timed lyric lines (only the times were used). Run from the repo root."""
import json
P='exercises.json'
d=json.load(open(P))
E={e['id']:e for e in d['exercises']}
def T(tr,nl,en): return {"tr":tr,"nl":nl,"en":en}
S={'i':T('Giriş','Intro','Intro'),'v':T('Kıta','Couplet','Verse'),'p':T('Ön nakarat','Pre-chorus','Pre-chorus'),'b':T('Köprü','Brug','Bridge'),'c':T('Nakarat','Refrein','Chorus')}
SYNC={
 'wwry':{'id':'6eCIQSHY8UI','map':[[0,1.273],[2,7.201],[3,10.187],[4,13.147],[5,16.139],[6,19.106],[7,22.033],[8,24.998],[10,30.976],[13,39.787],[14,42.764],[15,45.713],[16,48.607],[17,51.573],[19,57.547],[20,60.438],[21,63.412],[22,66.357],[23,69.238],[24,72.207],[25,75.147],[26,78.128],[27,81.071],[28,83.98],[30,89.883],[31,92.794],[32,95.659],[33,98.757],[34,101.627],[35,104.63],[36,107.509],[37,110.416],[38,113.392],[39,116.293],[40,119.264]]},
 'billie-jean':{'id':'Kr4EQDVETuA','map':[[0,0.197],[4,8.399],[8,16.613],[12,24.825],[16,33.038],[20,41.244],[24,49.456],[28,57.667],[32,65.874],[36,74.086],[40,82.291],[44,90.5],[48,98.702],[52,106.907],[56,115.107]],'clip':54,'sec':[('i',14),('v',20),('p',8),('c',12)]},  # 11 Dec evening: half a bar earlier (Alper heard the notes 2 beats late); verse 2 now starts exactly at bar 54
 'another-one':{'id':'b72gdhV_rXM','map':[[0,2.151],[4,10.884],[8,19.617],[12,28.351],[16,37.084],[20,45.816],[24,54.548],[28,63.279],[31,69.83]],'clip':28},
 'uptown-funk':{'id':'tYvFa2ARD24','map':[[0,0.287],[4,8.635],[8,16.981],[12,25.327],[16,33.675],[20,42.023],[24,50.372],[28,58.72],[32,67.067],[36,75.413],[40,83.76],[44,92.107],[45,94.194]],'clip':44,'sec':[('i',8),('v',16),('c',20)]},
 'believer':{'id':'Kx7B-XvmFtE','map':[[0,0.283],[4,7.964],[8,15.644],[12,23.323],[16,31.002],[20,38.682],[24,46.365],[28,54.046],[32,61.724],[36,69.4],[40,77.077],[44,84.756],[45,86.679]],'clip':44,'sec':[('i',4),('v',24),('c',16)]},
 'golden':{'id':'9_bTl2vvYQg','map':[[0,1.591],[48,95.249]],'clip':48},
 'cant-stop':{'id':'KxKV_E-wB10','map':[[0,0.27],[40,85.227]],'clip':40,'sec':[('i',4),('v',24),('c',12)]},
 'eye-tiger':{'id':'ktQ8FbzniLU','map':[[0,1.933],[4,10.77],[8,19.614],[12,28.449],[16,37.285],[20,46.118],[24,54.953],[28,63.776],[32,72.615],[36,81.454],[40,90.293],[44,99.135],[47,105.768]],'clip':46,'sec':[('i',21),('v',16),('c',9)]},
 'back-in-black':{'id':'9vWNauaZAgg','map':[[0,0.57],[1,3.278],[2,5.902],[3,8.545],[4,11.187],[5,13.845],[6,16.428],[7,19.081],[8,21.742],[9,24.428],[10,26.992],[11,29.66],[12,32.315],[13,34.936],[14,37.536],[15,40.195],[16,42.857],[17,45.52],[18,48.054],[19,50.587],[20,53.124],[21,55.662],[22,58.178],[23,60.687],[24,63.165],[25,65.717],[26,68.174],[27,70.601]],'clip':26,'sec':[('i',10),('v',8),('c',8)]},  # bar by bar: ≈90.5 BPM, from bar 17 (chorus) ≈95 (checked 11 Dec evening)
 'dance-monkey':{'id':'0Yy9YzdmTJA','map':[[0,1.553],[9,23.594],[10,25.839],[27,67.472]],'clip':27,'sec':[('i',3),('v',8),('p',8),('c',8)]},  # 98 BPM; after the stop in bar 9 the beat comes back 0.2 s early (checked 11 Dec evening)
 'roar':{'id':'6nJuUdc2qNg','map':[[0,0.372],[32,85.705]],'clip':31,'sec':[('i',2),('v',8),('p',7),('c',14)]},
 'soda-pop':{'id':'9cZ7Nl3Ynxo','map':[[0,0.197],[45,85.911]],'clip':45,'sec':[('i',9),('v',16),('p',8),('c',12)]},
 'seven-nation':{'sec':[('i',8),('v',16),('b',2),('c',8),('b',2)]},  # 11 Dec night, Alper's form: riff alone 4 + kick 4, vocals at bar 8, snare 16, bridge 24-25, chorus 26-33, bridge again; loops 0-35
}
G={'HH':'x-x-x-x-','BD':'x---x---','SN':'--x---x-'}
def section_bars(n):
    bars=[]
    for k in range(n):
        b=dict(G)
        if k==0: b['CR']='x-------';b['HH']='--x-x-x-'
        if k==n-1 and n>=2: b['HH']='x-x-----';b['BD']='x-------';b['SN']='--x-xxxx'   # fill: 8ths on 3 & 4 &
        bars.append(b)
    return bars
for id_,s in SYNC.items():
    e=E[id_]
    if 'id' in s: e['yt']={'id':s['id'],'map':s['map']}
    if 'clip' in s: e['clip']=s['clip']
    e.pop('ytq',None) if 'id' in s else None
    if 'sec' in s:
        tot=sum(n for _,n in s['sec']);assert tot==e.get('clip',tot),(id_,tot,e.get('clip'))
        vs=[v for v in e['variants'] if v['lv']!=5]
        cnt={}
        lines=[]
        for k,n in s['sec']:
            cnt[k]=cnt.get(k,0)+1
            lines.append({'name':S[k],'bars':section_bars(n)})
        vs.append({'lv':5,'name':T('Şarkının bölümleri','De delen van het nummer','The song’s sections'),'sub':2,'song':True,'lines':lines})
        e['variants']=vs
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
print('ok',[k for k,s in SYNC.items() if 'sec' in s])
