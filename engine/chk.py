import json,re,sys
for D in sys.argv[1:]:
    s=json.load(open(D+'/spec.json'));T=json.loads(open(D+'/timing.js').read().split('=',1)[1].rstrip(';'))
    r=[len(a)/(t[1]-t[0]) for a,t in zip(s['say'],T)];m=sorted(r)[len(r)//2]
    bad=[(i,round(x/m,2)) for i,x in enumerate(r) if x/m<0.7 or x/m>1.4]
    print(D.split('/')[-1],'dur',T[-1][1],'cps',round(m,1),'OUTLIERS',bad)
