import json,subprocess
W=json.load(open('words.json'));TEMPO=1.42;GAP=0.10
# garder [start-.02, end+.04] ; gaps compressés
segs=[];
for w,s,e in W:
    a=max(0,s-.02);b=e+.04
    if segs and a-segs[-1][1]<=GAP*1.0+0.0001: segs[-1][1]=b
    elif segs and a<segs[-1][1]: segs[-1][1]=b
    else: segs.append([a,b])
# cap: si gap original > GAP on ne garde que GAP (silence) ; ici on recolle sans silence + petit silence
fc=''; 
for i,(a,b) in enumerate(segs): fc+=f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.02):.3f}:d=0.02[s{i}];'
# petit silence 0.09 entre segments
fc+=''.join(f'[s{i}]' + (f'aevalsrc=0:d=0.09:s=44100[g{i}];' if False else '') for i in range(0))
parts=''
for i in range(len(segs)):
    parts+=f'[s{i}]'
    if i<len(segs)-1: parts+=f'[g{i}]'
sil=''.join(f'aevalsrc=0:d=0.09:s=44100[g{i}];' for i in range(len(segs)-1))
fc+=sil+parts+f'concat=n={2*len(segs)-1}:v=0:a=1,atempo={TEMPO}[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.mp3','-filter_complex',fc,'-map','[o]','-ar','44100','voice.wav'],check=True)
# mapping des temps
tt=0;mp=[]
for i,(a,b) in enumerate(segs):
    mp.append((a,b,tt));tt+=(b-a)+(0.09 if i<len(segs)-1 else 0)
def new(t):
    for a,b,o in mp:
        if a<=t<=b: return (o+(t-a))/TEMPO
    # dans un gap : après le segment précédent
    prev=[m for m in mp if m[1]<=t][-1]; return (prev[2]+(prev[1]-prev[0]))/TEMPO
out=[(w,round(new(s),2),round(new(e),2)) for w,s,e in W]
json.dump(out,open('words_new.json','w'),ensure_ascii=False)
d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice.wav'],capture_output=True,text=True).stdout)
print('durée',round(d,2));print(out)
