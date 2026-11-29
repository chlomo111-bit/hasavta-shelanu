import subprocess, os
# Hanouka ép.4 « למה קוראים להם מכבים ? » 29.11 — segments gardés de la prise unique (secondes d'origine, scribe)
SEGS=[(0.10,1.60),(1.98,3.74),(4.00,5.90),(6.10,7.66),(8.06,8.90),(9.16,11.16),(11.18,12.92),(13.36,14.42),(14.90,16.86),(17.26,18.18),(18.38,21.18),(21.58,22.62),(22.98,24.38),(24.74,26.34),(26.66,29.52)]
TEMPO=1.2
D='/root/hn'
f=''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.03:.3f}:d=0.03[s{i}];' for i,(a,b) in enumerate(SEGS))
f+=''.join(f'[s{i}]' for i in range(len(SEGS)))+f'concat=n={len(SEGS)}:v=0:a=1,atempo={TEMPO}[o]'
if os.environ.get('CUT'): subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/raw/raw.mp3','-filter_complex',f,'-map','[o]','-ar','44100',D+'/voice.mp3'],check=True)
def m(t):
    acc=0
    for a,b in SEGS:
        if t<=b: return (acc+max(0,t-a))/TEMPO
        acc+=b-a
    return acc/TEMPO
def seg_start(i): return sum(b-a for a,b in SEGS[:i])/TEMPO
TOTAL=sum(b-a for a,b in SEGS)/TEMPO
if __name__=='__main__': print('total',round(TOTAL,2),[round(seg_start(i),2) for i in range(len(SEGS))])
