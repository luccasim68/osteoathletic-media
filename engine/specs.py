import json,os
OUT='/home/claude/osteo/batch1'
FIG='/tmp/claude-0/-home-claude/00911bc5-c7cd-5ba2-bcd0-1131d4847905/scratchpad/prebuild/OA-501/img/fig.png'
def rd(src,**k): d={'src':src,'scale':1.15,'cx':376,'cy':672,'tx':540,'ty':1130};d.update(k);return d
F=lambda p:[round(116.5+.95*p[0],1),round(313.4+.95*p[1],1)]
SBL=[F(p) for p in [[418,1233],[360,1235],[306,1224],[298,1170],[295,1100],[292,1030],[300,965],[306,940],[302,870],[304,800],[296,750],[298,712],[318,676],[333,630],[336,575]]]
SFL=[F(p) for p in [[455,1214],[405,1200],[362,1150],[355,1050],[374,950],[398,860],[402,790],[398,710],[402,620],[424,548],[405,470],[376,420],[352,382]]]
def end(fr,tag,lines,follow,src,img=None,tagcol='ice'):return {'type':'end','from':fr,'to':99,'tag':tag,'tagcol':tagcol,'lines':lines,'follow':follow,'src':src,'img':img}
S={}
# ---------------- R03 ----------------
S['OA-505']=dict(slug='HC3_neck',title='Hidden Connections #3',
 say=["Want to turn your neck further? Stretch your legs.","Sounds wrong, right? Researchers in Frankfurt tested exactly that.","Sixty-three healthy adults. One group stretched only their calves and hamstrings.","Another group stretched their neck instead.","The leg group gained neck mobility. About as much as the neck group.","And nobody touched their neck.","But here's the catch. The effect didn't follow the direction of the stretch.","So it may not be the fascia pulling at all.","It may be your nervous system, simply allowing more range everywhere.","Stiff neck after a long day? Try thirty seconds on each calf and hamstring, three rounds. Then turn your head again.","Follow for part four: why your arms make walking cheaper."],
 heads=[["Want a looser *neck*?|Stretch your *legs*.","ice"],["Researchers|*tested* it.","ice"],["63 adults:|*legs only*.","ice"],["Group 2:|*neck* stretch.","ice"],["Legs ≈ *neck*.","grn"],["Nobody touched|the *neck*.","grn"],["The *catch*.","amb"],["Maybe not|the *fascia*.","amb"],["Maybe your|*nervous system*.","red"],["Try it:|*3 × 30 s*.","grn"],None],
 status=[["NECK","stiff?","red"],None,["STUDY","randomized","ice"],None,["NECK RANGE","improved","grn"],None,["DIRECTION","not specific","amb"],None,["MECHANISM","open","red"],["TRY IT","3 × 30 s","grn"],None],
 ev=[["ILLUSTRATION","LINE DRAWN BY US"],["WILKE ET AL. 2016","RCT · n = 63 · HEALTHY"],None,None,None,None,None,None,None,["OUR TAKEAWAY","NOT MEDICAL ADVICE"],None],
 imgs={'fig':{'src':FIG,'raw':1},'cerv':rd('a_cervical.png')},clips={'lunge':{'src':'v_lunge.mp4'}},
 scenes=[{'type':'img','img':'fig','from':0,'to':2,'zoom':[1,1.04],'lines':[{'pts':SBL,'at':0,'dur':1.8}],'tags':[{'x':720,'y':720,'text':'NECK?','col':'red','at':0}]},
  {'type':'cards','from':2,'to':5,'cards':[{'k':'GROUP 1 · LEGS ONLY','v':'Neck range ↑','col':'grn','mark':'✓','at':2},{'k':'GROUP 2 · NECK STRETCH','v':'Neck range ↑','col':'grn','mark':'✓','at':3},{'k':'RESULT','v':'About the same gain','col':'ice','at':4}]},
  {'type':'img','img':'cerv','from':5,'to':6,'tags':[{'x':540,'y':1440,'text':'Not touched','col':'grn','at':5}]},
  {'type':'cards','from':6,'to':9,'cards':[{'k':'DIRECTION-SPECIFIC?','v':'No','col':'amb','mark':'✗','at':6},{'k':'FASCIA PULLING?','v':'Unclear','col':'amb','mark':'?','at':7},{'k':'NERVOUS SYSTEM?','v':'Possible','col':'red','mark':'?','at':8}]},
  {'type':'clip','clip':'lunge','from':9,'to':10,'tags':[{'x':540,'y':1420,'text':'30 s × 3 each side','col':'grn','at':9}]},
  end(10,'HIDDEN CONNECTIONS  #4',[["Why your *arms*",'ink'],["make walking",'ink'],["cheaper.",'ice']],'Follow for part 4.','WILKE ET AL. 2016 · NOT MEDICAL ADVICE')],
 cover=dict(tag='HIDDEN CONNECTIONS  #3',head='Want a looser *neck*?|Stretch your *legs*.',col='ice',src='WILKE ET AL. 2016 · RCT · 63 ADULTS',lines=[{'pts':SBL}]),
 caption="Want a looser neck? Stretch your legs. A randomized trial tested it.\nWould you have guessed this one?\nSource: Wilke et al. 2016 (RCT, n = 63 healthy adults). Short-term effect - mechanism still unclear.\nSend this to someone with a stiff neck.\n#osteoathletic #fascia #neckpain #mobility #over40")
# ---------------- R04 ----------------
S['OA-506']=dict(slug='HC4_armswing',title='Hidden Connections #4',
 say=["Try walking without swinging your arms. Feels weird, doesn't it?","There's a reason for that.","Your arms and your legs work as one system.","When your right leg steps forward, your left arm swings forward. Your body twists, and the arms cancel it out.","Researchers measured it. Holding your arms still made walking cost about twelve percent more energy.","Swinging them the wrong way round? Twenty-six percent more.","That's a big price for doing nothing with your arms.","It was a small lab study. But the message is simple.","On your next walk, let your arms swing. They're not decoration.","Follow for part five: can you really release fascia?"],
 heads=[["Walk *without*|your arms?","ice"],["There's a *reason*.","ice"],["Arms + legs:|*one system*.","ice"],["Opposite arm,|*opposite leg*.","ice"],["Arms held:|*+12 %* energy.","red"],["Wrong swing:|*+26 %*.","red"],["A big *price*.","amb"],["Small study.|*Clear* message.","amb"],["Let your arms|*swing*.","grn"],None],
 status=[["ARMS","still","red"],None,["SYSTEM","linked","ice"],None,["COST","+12 %","red"],["COST","+26 %","red"],None,["EVIDENCE","small study","amb"],["TRY IT","swing","grn"],None],
 ev=[["ILLUSTRATION",""],None,None,None,["COLLINS ET AL. 2009","PROC R SOC B · LAB STUDY"],None,None,None,["OUR TAKEAWAY","NOT MEDICAL ADVICE"],None],
 imgs={'sling':rd('a_oblique_sling.png')},clips={'run':{'src':'v_run.mp4'}},
 scenes=[{'type':'clip','clip':'run','from':0,'to':3,'speed':.7,'tags':[{'x':540,'y':1440,'text':'Arms swing for a reason','col':'ice','at':1}]},
  {'type':'img','img':'sling','from':3,'to':4,'tags':[{'x':540,'y':1440,'text':'Opposite arm · opposite leg','col':'ice','at':3}]},
  {'type':'bars','from':4,'to':8,'title':'ENERGY COST OF WALKING VS NORMAL SWING','max':30,'rows':[{'label':'NORMAL','val':0,'txt':'baseline','col':'grn','dec':0,'at':4},{'label':'ARMS HELD','val':12,'txt':'+# %','col':'red','dec':0,'at':4},{'label':'WRONG SWING','val':26,'txt':'+# %','col':'red','dec':0,'at':5}],'foot':'COLLINS ET AL. 2009 · SMALL LAB STUDY','footY':1260,'stamps':[{'at':6,'text':'+26 %','sub':'FOR NOTHING','col':'red','x':760,'y':1390}]},
  {'type':'clip','clip':'run','from':8,'to':9,'speed':.7,'tags':[{'x':540,'y':1440,'text':'Let them swing','col':'grn','at':8}]},
  end(9,'HIDDEN CONNECTIONS  #5',[["Can you really",'ink'],["*release*",'ice'],["your fascia?",'ink']],'Follow for part 5.','COLLINS ET AL. 2009 · NOT MEDICAL ADVICE')],
 cover=dict(tag='HIDDEN CONNECTIONS  #4',head='Walk *without*|your arms?',col='ice',src='COLLINS ET AL. 2009 · LAB STUDY'),
 caption="Walking without swinging your arms costs you more energy. Here's the number.\nTry it on your next walk - does it feel strange?\nSource: Collins et al., Proc R Soc B 2009 (small lab study). Energy cost measured, not long-term health.\nSend this to someone who walks with their hands in their pockets.\n#osteoathletic #walking #biomechanics #over40 #healthyaging")
# ---------------- R06 ----------------
S['OA-507']=dict(slug='HC5_release',title='Hidden Connections #5',
 say=["Your therapist probably didn't release your fascia. At least not the tough kind.","Researchers built a three-dimensional model of human fascia.","They calculated the force needed to change the thick fascia of your thigh and the sole of your foot.","The answer? Far more than human hands can apply.","Even one percent of change needed forces way beyond a normal treatment.","So why does it feel so much better afterwards?","The likely answer: your skin and your nerves respond, your brain lowers the guard, and your muscles let go.","The relief is real. The explanation is different.","And the thin, soft fascia just under your skin? That one does give.","Therapists, what do you tell your patients? Comment below."],
 heads=[["They didn't *release*|your fascia.","red"],["A *3D model*.","ice"],["Thigh + foot|*fascia*.","ice"],["Far beyond|*human hands*.","red"],["Even *1 %*|change.","red"],["So why does it|feel *better*?","amb"],["Nerves. Brain.|*Muscles*.","ice"],["Relief: *real*.","grn"],["Thin fascia:|*does give*.","grn"],None],
 status=[["FASCIA","released?","red"],["STUDY","model","ice"],None,["FORCE NEEDED","huge","red"],None,["RELIEF","why?","amb"],["NERVOUS SYSTEM","likely","ice"],["RELIEF","real","grn"],["SOFT FASCIA","deforms","grn"],None],
 ev=[["ILLUSTRATION",""],["CHAUDHRY ET AL. 2008","JAOA · MATHEMATICAL MODEL"],None,["MODEL, NOT MEASURED",""],None,None,["LIKELY EXPLANATION","NOT PROVEN"],None,["CHAUDHRY 2008","SUPERFICIAL FASCIA"],None],
 imgs={'plantar':rd('a_plantar.png'),'brain':rd('a_brain.png')},clips={},
 scenes=[{'type':'img','img':'plantar','from':0,'to':2,'tags':[{'x':540,'y':1440,'text':'Thick fascia','col':'red','at':0}]},
  {'type':'paper','from':2,'to':3,'j':'J AM OSTEOPATH ASSOC · 2008','title':'Three-Dimensional Mathematical Model for Deformation of Human Fasciae in Manual Therapy','meta':'CHAUDHRY ET AL. · MODEL STUDY'},
  {'type':'bars','from':3,'to':5,'title':'FORCE (SCHEMATIC, NOT TO SCALE)','max':100,'rows':[{'label':'HANDS','val':8,'txt':'typical','col':'ice','dec':0,'at':3},{'label':'NEEDED','val':100,'txt':'far more','col':'red','dec':0,'at':3}],'foot':'FASCIA LATA + PLANTAR FASCIA · 1 % CHANGE','footY':1060,'stamps':[{'at':4,'text':'NOT EVEN','sub':'CLOSE','col':'red','x':560,'y':1300}]},
  {'type':'img','img':'brain','from':5,'to':7,'tags':[{'x':540,'y':1440,'text':'Nerves · brain · muscle tone','col':'ice','at':6}]},
  {'type':'cards','from':7,'to':9,'cards':[{'k':'RELIEF','v':'Real','col':'grn','mark':'✓','at':7},{'k':'THICK FASCIA STRETCHED','v':'Unlikely','col':'red','mark':'✗','at':7},{'k':'SOFT SUPERFICIAL FASCIA','v':'Does give','col':'grn','mark':'✓','at':8}]},
  end(9,'TALK TO US',[["Therapists:",'ink'],["what do you",'ink'],["*tell patients?*",'ice']],'Comment below.','CHAUDHRY ET AL. 2008 · MODEL, NOT MEASURED')],
 cover=dict(tag='HIDDEN CONNECTIONS  #5',head='They didn\'t *release*|your fascia.',col='red',src='CHAUDHRY ET AL. 2008 · JAOA'),
 caption="Can a therapist really release your fascia? A model study did the math.\nTherapists - what do you tell your patients?\nSource: Chaudhry et al., JAOA 2008 (mathematical model, not measured in patients). Relief is real - the explanation is different.\nSend this to your manual therapist.\n#osteoathletic #fascia #manualtherapy #osteopathy #mythbusting")
# ---------------- R07 ----------------
S['OA-508']=dict(slug='MC3_frontline',title='Myth Check #3',
 say=["This fascia line is in almost every textbook. It has zero evidence.","A review checked sixty-two dissection studies on six famous lines.","Three of them: strong evidence.","Two: moderate evidence.","And the line down the front of your body, from your toes to your skull?","Seven studies. Not one link verified.","To be fair: not disproven. Just not found.","So if someone treats your neck through your shins, ask them why.","Follow for more myth checks."],
 heads=[["In every textbook.|*Zero* evidence.","red"],["*62* dissection|studies.","ice"],["3 lines:|*strong*.","grn"],["2 lines:|*moderate*.","amb"],["The *front line*?","red"],["*0* links|verified.","red"],["Not disproven.|*Not found*.","amb"],["Ask them *why*.","ice"],None],
 status=[["FRONT LINE","evidence?","red"],["REVIEW","62 studies","ice"],["3 LINES","strong","grn"],["2 LINES","moderate","amb"],["FRONT LINE","checking","amb"],["FRONT LINE","no evidence","red"],None,["YOUR MOVE","ask why","ice"],None],
 ev=[["ILLUSTRATION","LINE DRAWN BY US"],["WILKE ET AL. 2016","ARCH PHYS MED REHABIL"],None,None,None,["WILKE 2016","7 STUDIES ON THIS LINE"],None,None,None],
 imgs={'fig':{'src':FIG,'raw':1}},clips={},
 scenes=[{'type':'img','img':'fig','from':0,'to':1,'lines':[{'pts':SFL,'at':0,'dur':2,'col':'red','dash':[16,14],'glow':False,'w':7}]},
  {'type':'paper','from':1,'to':2,'j':'ARCH PHYS MED REHABIL · 2016','title':'What Is Evidence-Based About Myofascial Chains: A Systematic Review','meta':'WILKE ET AL. · 62 DISSECTION STUDIES','big':{'to':6,'sub':['POPULAR LINES CHECKED'],'size':220}},
  {'type':'cards','from':2,'to':4,'cards':[{'k':'3 LINES','v':'Strong evidence','col':'grn','mark':'✓','at':2},{'k':'2 LINES','v':'Moderate evidence','col':'amb','mark':'~','at':3}]},
  {'type':'img','img':'fig','from':4,'to':7,'lines':[{'pts':SFL,'at':4,'dur':1.8,'col':'red','dash':[16,14],'glow':False,'w':7}],'tags':[{'x':780,'y':1250,'text':'0 links verified','col':'red','at':5}]},
  {'type':'cards','from':6,'to':8,'cards':[{'k':'DISPROVEN?','v':'No','col':'amb','mark':'✗','at':6},{'k':'VERIFIED IN DISSECTION?','v':'No','col':'red','mark':'✗','at':6},{'k':'YOUR MOVE','v':'Ask why','col':'ice','at':7}]},
  end(8,'MYTH CHECK',[["Evidence",'ink'],["over",'ink'],["*theory*.",'ice']],'Follow for more myth checks.','WILKE ET AL. 2016 · 62 DISSECTION STUDIES',tagcol='red')],
 cover=dict(tag='MYTH CHECK  #3',tagcol='red',head='In every textbook.|*Zero* evidence.',col='red',src='WILKE ET AL. 2016 · 62 DISSECTION STUDIES',lines=[{'pts':SFL,'col':'red','dash':[16,14],'glow':False,'w':7}]),
 caption="This fascia line is in almost every textbook. In dissection studies, none of its links were verified.\nHad you heard of the front line before?\nSource: Wilke et al., Arch Phys Med Rehabil 2016 (systematic review, 62 dissection studies). Not disproven - just not found.\nSend this to someone who loves fascia talk.\n#osteoathletic #fascia #anatomy #mythbusting #evidencebased")

import random
VOICES={'arthur':'30fc8796-ceb6-4a66-b3a7-4a145ef7f346','fraser':'6705e465-7b52-5915-a1d8-b1222885e01d'}
if __name__=='__main__':
    import sys
    only=sys.argv[1:] 
    random.seed(29)
    for k,v in S.items():
        if only and k not in only: continue
        d=os.path.join(OUT,k); os.makedirs(d,exist_ok=True)
        vf=os.path.join(d,'voice_choice.txt')
        if os.path.exists(vf): v['voice']=open(vf).read().strip()
        else:
            v['voice']=random.choice(['fraser','fraser','arthur','arthur','fraser']); open(vf,'w').write(v['voice'])
        v['id']=k
        json.dump(v,open(os.path.join(d,'spec.json'),'w'),indent=1,ensure_ascii=False)
        print(k,v['voice'],len(v['say']))
