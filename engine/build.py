#!/usr/bin/env python3
"""build.py prep DIR  -> images, clips, spec.js, oa.html
   build.py timing DIR voice.mp3 -> voice.wav + timing.js (whole-script voice split into phrases)
   build.py mux DIR OUT.mp4 -> mux voice, thumb-first"""
import sys,os,json,re,subprocess,shutil
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
L='/home/claude/osteo/hf/light'; ENG=os.path.dirname(os.path.abspath(__file__))
W,H=1080,1920
def base():
    c1=np.array([0xF3,0xF4,0xF6],np.float32);c2=np.array([0xD9,0xDE,0xE3],np.float32)
    return np.stack([c1+(c2-c1)*y/H for y in range(H)])[:,None,:].repeat(W,1)
def place(src,out,scale,cx,cy,tx,ty,feather=140):
    im=Image.open(src).convert('RGB');w,h=im.size;im=im.resize((int(w*scale),int(h*scale)),Image.LANCZOS)
    m=Image.new('L',im.size,0);d=ImageDraw.Draw(m);f=feather;d.rectangle([f,f,im.size[0]-f,im.size[1]-f],fill=255);m=m.filter(ImageFilter.GaussianBlur(f/2.2))
    x0=int(tx-cx*scale);y0=int(ty-cy*scale);B=base();A=np.zeros((H,W),np.float32);P=np.zeros((H,W,3),np.float32)
    ar=np.asarray(im,np.float32);mr=np.asarray(m,np.float32)/255
    xa,ya=max(0,x0),max(0,y0);xb,yb=min(W,x0+im.size[0]),min(H,y0+im.size[1])
    if xb>xa and yb>ya:
        P[ya:yb,xa:xb]=ar[ya-y0:yb-y0,xa-x0:xb-x0];A[ya:yb,xa:xb]=mr[ya-y0:yb-y0,xa-x0:xb-x0]
    o=B*(1-A[...,None])+P*A[...,None];Image.fromarray(o.clip(0,255).astype(np.uint8)).save(out,quality=92)
def prep(D):
    sp=json.load(open(f'{D}/spec.json'));os.makedirs(f'{D}/img',exist_ok=True)
    imgs={}
    for k,v in sp.get('imgs',{}).items():
        out=f'{D}/img/{k}.jpg'
        if not os.path.exists(out):
            src=v['src'] if v['src'].startswith('/') else f"{L}/{v['src']}"
            if v.get('raw'): Image.open(src).convert('RGB').save(out,quality=92)
            else: place(src,out,v.get('scale',1.3),v.get('cx',376),v.get('cy',672),v.get('tx',540),v.get('ty',1050))
        imgs[k]=f'img/{k}.jpg'
    clips={}
    for k,v in sp.get('clips',{}).items():
        d=f'{D}/clips/{k}';os.makedirs(d,exist_ok=True)
        if not os.listdir(d):
            src=v['src'] if v['src'].startswith('/') else f"{L}/{v['src']}"
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','fps=30,scale=1080:1920','-q:v','4',f'{d}/f%03d.jpg'],check=True)
        clips[k]={'dir':f'clips/{k}','n':len(os.listdir(d))}
    js=dict(sp);js['imgs']=imgs;js['clips']=clips
    open(f'{D}/spec.js','w').write('window.SPEC='+json.dumps(js)+';')
    shutil.copy(f'{ENG}/tpl.html',f'{D}/oa.html')
    print('prep ok',D,len(imgs),'imgs',len(clips),'clips')
def timing(D,mp3):
    sp=json.load(open(f'{D}/spec.json'));say=sp['say'];N=len(say)
    tempo=sp.get('tempo',1.04)
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-af',f'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,atempo={tempo},highpass=f=60','-ac','1','-ar','48000',f'{D}/voice.wav'],check=True)
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{D}/voice.wav'],capture_output=True,text=True).stdout)
    out=subprocess.run(['ffmpeg','-i',f'{D}/voice.wav','-af','silencedetect=noise=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',out)];se=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',out)]
    sil=[(a,b) for a,b in zip(ss,se) if b-a>=0.12]
    chars=np.array([len(s)+2 for s in say],float)
    sil=[(a,b) for a,b in sil if a>0.2 and b<dur-0.2]
    M=len(sil);mids=[(a+b)/2 for a,b in sil];rate=dur/chars.sum()
    import math
    INF=1e18
    # dp[k][j]: phrase k ends at silence j (k=0..N-2)
    def pc(k,t0,t1):
        e=chars[k]*rate;d=max(t1-t0,0.05);return math.log(d/e)**2
    dp=[[INF]*M for _ in range(N-1)];bk=[[-1]*M for _ in range(N-1)]
    for j in range(M):
        dp[0][j]=pc(0,0,sil[j][0])-0.15*min(sil[j][1]-sil[j][0],0.6)
    for k in range(1,N-1):
        for j in range(M):
            bonus=0.15*min(sil[j][1]-sil[j][0],0.6)
            for i in range(j):
                if dp[k-1][i]>=INF: continue
                c=dp[k-1][i]+pc(k,sil[i][1],sil[j][0])-bonus
                if c<dp[k][j]: dp[k][j]=c;bk[k][j]=i
    best=None
    for j in range(M):
        if dp[N-2][j]>=INF: continue
        c=dp[N-2][j]+pc(N-1,sil[j][1],dur)
        if best is None or c<best[0]: best=(c,j)
    idx=[];j=best[1]
    for k in range(N-2,-1,-1): idx.append(j);j=bk[k][j]
    idx=idx[::-1];cuts=[sil[j] for j in idx]
    T=[];start=0.0
    for k in range(N):
        end=cuts[k][0] if k<N-1 else dur
        T.append([round(start,3),round(end,3)])
        start=cuts[k][1] if k<N-1 else dur
    open(f'{D}/timing.js','w').write('window.TIMING='+json.dumps(T)+';')
    print('timing',D,'dur',round(dur,2),'phrases',N);[print(i,T[i],say[i][:50]) for i in range(N)]
def mux(D,OUT):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/_v.mp4','-i',f'{D}/voice.wav','-filter_complex','[1:a]adelay=40|40,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad[a]','-map','0:v','-map','[a]','-shortest','-c:v','copy','-c:a','aac','-b:a','192k',f'{D}/_raw.mp4'],check=True)
    subprocess.run(['bash','/home/claude/osteo/prod/thumbfirst.sh',f'{D}/_raw.mp4',f'{D}/cover.png',OUT],check=True)
    os.remove(f'{D}/_raw.mp4');print('mux ok',OUT)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='prep':prep(sys.argv[2])
    elif m=='timing':timing(sys.argv[2],sys.argv[3])
    elif m=='mux':mux(sys.argv[2],sys.argv[3])
