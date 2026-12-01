import json,re
EM={'HIDDEN CONNECTIONS':'🔗','MYTH CHECK':'❌','SELF-TEST':'⏱️','STRENGTH SIGNALS':'💪','BONES':'🦴','MUSCLE':'💪','HEART':'❤️','METABOLISM':'🩸','BRAIN':'🧠','WALKING':'🚶','BACK':'🧍','FALLS':'⚖️','SHOULDER':'🏋️','KNEE':'🦵','TENDON':'🦶','FOOT':'🦶','INJURY':'🛡️','SOFA':'🛋️','MOBILITY':'🤸','LONGEVITY':'⏳','PELVIC FLOOR':'🌸','BALANCE':'⚖️','HIP':'🦴','HAND':'✋'}
def fmt(cap,series):
    L=[l.strip() for l in cap.strip().split('\n') if l.strip()]
    tags=[l for l in L if l.startswith('#')];L=[l for l in L if not l.startswith('#')]
    src=[l for l in L if l.lower().startswith('source')]
    rest=[l for l in L if l not in src]
    hook=rest[0];q=rest[1] if len(rest)>2 else None;cta=rest[-1] if len(rest)>1 else None
    e=EM.get(series,'👉')
    out=[f"{e} {hook}",""]
    if q: out+=[f"💬 {q}",""]
    for s in src: out+=[f"📚 {s}",""]
    if cta: out+=[f"📤 {cta}",""]
    out+=tags
    t='\n'.join(out)
    t=t.replace('–','-').replace('—','-')
    return t
def series_of(tag):
    t=re.sub(r'\s+#.*','',tag).strip().upper()
    return t
blocks=[]
# batch 1
raw=open('/home/claude/osteo/final/captions_batch_2026-11-29.md').read()
b1=[]
for part in raw.split('## ')[1:]:
    title,_,cap=part.partition('\n')
    ser='HIDDEN CONNECTIONS' if 'Hidden' in title else 'MYTH CHECK' if 'Myth' in title else 'MYTH CHECK'
    b1.append((title.strip(),fmt(cap,ser)))
# OA-500
b2=[('OA-500 - Sofa Seat Height (Fraser)',fmt("""Hard to get up from a low couch? Seat height changes the load on your hips and knees.
Is your couch too low?
Source: Yoshioka et al., Biomed Eng Online 2014 (n = 8, age ~26, lab study); Ng et al. (n = 33 women 55+). Small studies.
Send this to someone with a low couch.
#osteoathletic #kneepain #hippain #over50 #healthyaging""",'SOFA'))]
def frombatch(a,b):
    R=[]
    for n in range(a,b+1):
        s=json.load(open(f'/home/claude/osteo/batch1/OA-{n}/spec.json'))
        tag=s['cover']['tag'] if 'cover' in s else s['title']
        ser=series_of(tag)
        R.append((f"OA-{n} - {re.sub(r'\s+',' ',tag).title()} ({s['voice'].capitalize()})",fmt(s['caption'],ser),s.get('note')))
    return R
b2=[(a,b,None) for a,b in b2]+frombatch(505,523)
b3=frombatch(524,553)
b4=frombatch(554,583)
import os
EM.update({'ELBOW':'💪','NECK':'🧍','SLEEP':'😴'})
b5=frombatch(584,613)
b6=frombatch(614,653) if os.path.exists('/home/claude/osteo/final/.b6done') else []
b7=frombatch(654,693) if os.path.exists('/home/claude/osteo/final/.b7done') else []
b8=frombatch(694,723) if os.path.exists('/home/claude/osteo/final/.b8done') else []
DUP={524,528,529,530,537,541,542,543,546,550,555,576}
b1=[(a,b,None) for a,b in b1]
LAST=723 if b8 else 693 if b7 else 653 if b6 else 613
out=[f'# 🎬 osteoathletic - Alle Captions (OA-500 bis OA-{LAST})','',
 'Copy-paste-fertig. Jede Caption: Hook, Frage, Quelle, CTA, max. 5 Hashtags. Nur normale Bindestriche "-".','',
 f'**Inhalt:** Batch 1 ({len(b1)}) · Batch 2 ({len(b2)}) · Batch 3 ({len(b3)}) · Batch 4 ({len(b4)}) · Batch 5 ({len(b5)})'+(f' · Batch 6 ({len(b6)})' if b6 else '')+(f' · Batch 7 ({len(b7)})' if b7 else '')+(f' · Batch 8 ({len(b8)})' if b8 else '')+f' = **{len(b1)+len(b2)+len(b3)+len(b4)+len(b5)+len(b6)+len(b7)+len(b8)} Captions**','','⚠️ = Thema gibt es auch schon in deinen alten Reels im blauen Design. Nur eine Version posten.','']
i=0
for name,B in [('Batch 1 - OA-501 bis OA-504 (+ Karussell C01)',b1),('Batch 2 - OA-500, OA-505 bis OA-523',b2),('Batch 3 - OA-524 bis OA-553',b3),('Batch 4 - OA-554 bis OA-583',b4),('Batch 5 - OA-584 bis OA-613',b5)]+([('Batch 6 - OA-614 bis OA-653',b6)] if b6 else [])+([('Batch 7 - OA-654 bis OA-693',b7)] if b7 else [])+([('Batch 8 - OA-694 bis OA-723',b8)] if b8 else []):
    out+=['---','',f'## {name}','']
    for t,c,nt in B:
        i+=1
        dup=' ⚠️' if any(f'OA-{d} ' in t for d in DUP) else ''
        out+=[f'### {i}. {t}{dup}','','```',c,'```','']
        if nt: out+=[f"📊 Story-Umfrage (nicht in die Caption): {nt.split(':',1)[1].strip()}",'']
txt='\n'.join(out)
assert '–' not in txt and '—' not in txt
open(f'/home/claude/osteo/final/osteoathletic_ALLE_Captions_OA500-{LAST}.md','w').write(txt)
print(i)
