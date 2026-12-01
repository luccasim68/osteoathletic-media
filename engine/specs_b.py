from specs import *
def bars(fr,to,title,rows,mx,foot,stamps=None,**k):
    d={'type':'bars','from':fr,'to':to,'title':title,'rows':rows,'max':mx,'foot':foot,'footY':k.pop('footY',1260)};d.update(k)
    if stamps:d['stamps']=stamps
    return d
def row(l,v,c,at,txt='#',dec=0):return {'label':l,'val':v,'col':c,'at':at,'txt':txt,'dec':dec}
def cards(fr,to,cs,**k):d={'type':'cards','from':fr,'to':to,'cards':[{'k':a,'v':b,'col':c,'mark':m,'at':at} for a,b,c,m,at in cs]};d.update(k);return d
def img(i,fr,to,tags=(),**k):d={'type':'img','img':i,'from':fr,'to':to,'zoom':[1,1.05],'tags':[{'x':540,'y':1440,'text':t,'col':c,'at':a} for t,c,a in tags]};d.update(k);return d
def clip(c,fr,to,tags=(),speed=1,**k):d={'type':'clip','clip':c,'from':fr,'to':to,'speed':speed,'tags':[{'x':540,'y':1440,'text':t,'col':c2,'at':a} for t,c2,a in tags]};d.update(k);return d
def paper(fr,to,j,title,meta,big=None):d={'type':'paper','from':fr,'to':to,'j':j,'title':title,'meta':meta};d.update({'big':big} if big else {});return d
NMA='NOT MEDICAL ADVICE'
# ---------- R10 stretching ----------
S['OA-509']=dict(slug='MC4_stretch',title='Myth Check #4',
 say=["Your warm-up stretch might be making you weaker. A little.","A big review pooled the research on stretching before exercise.","Static stretching, right before effort: about four percent less performance.","Stretch and push against a partner first: about four and a half.","A dynamic warm-up, moving through the range: about one percent better.","But here's what nobody tells you.","Hold each stretch under a minute, and the loss shrinks to about one percent.","Add some movement after stretching, and it mostly disappears.","So: short holds, then move. Long holds after your workout.","Save this for your next leg day."],
 heads=[["Your stretch makes|you *weaker*?","red"],["A big *review*.","ice"],["Static: *-3.7 %*.","red"],["PNF: *-4.4 %*.","red"],["Dynamic: *+1.3 %*.","grn"],["The part nobody|*tells you*.","amb"],["Under 60 s:|only *-1.1 %*.","amb"],["Then move:|*no clear loss*.","grn"],["Short holds.|Then *move*.","grn"],None],
 status=[["STRETCH","before lifting","red"],["REVIEW","meta-analysis","ice"],["STATIC","-3.7 %","red"],["PNF","-4.4 %","red"],["DYNAMIC","+1.3 %","grn"],None,["HOLD < 60 S","-1.1 %","amb"],["+ MOVEMENT","no clear effect","grn"],["TRY IT","short + move","grn"],None],
 ev=[["ILLUSTRATION",""],["BEHM ET AL. 2016","APPL PHYSIOL NUTR METAB"],None,None,None,None,["BEHM 2016","HOLDS ≥ 60 S: -4.6 %"],None,["OUR TAKEAWAY",NMA],None],
 imgs={'thigh':rd('a_thigh_xs.png')},clips={'lunge':{'src':'v_lunge.mp4'},'squat':{'src':'v_squat.mp4'}},
 scenes=[clip('lunge',0,2,[('Static stretch before lifting?','red',0)],.6),
  bars(2,5,'PERFORMANCE RIGHT AFTER WARM-UP',[row('STATIC',-3.7,'red',2,'# %',1),row('PNF',-4.4,'red',3,'# %',1),row('DYNAMIC',1.3,'grn',4,'+# %',1)],5,'BEHM ET AL. 2016 · META-ANALYSIS'),
  bars(5,8,'STATIC STRETCH: HOLD TIME',[row('≥ 60 S',-4.6,'red',5,'# %',1),row('< 60 S',-1.1,'amb',6,'# %',1),row('+ MOVE',0,'grn',7,'≈ 0')],5,'BEHM ET AL. 2016',stamps=[{'at':7,'text':'MOSTLY','sub':'GONE','col':'grn','x':740,'y':1390}]),
  clip('squat',8,9,[('Short holds → then move','grn',8)],.8),
  end(9,'MYTH CHECK',[["Short holds.",'ink'],["Then *move*.",'grn'],["Save this.",'ink']],'Save for leg day.','BEHM ET AL. 2016 · '+NMA,tagcol='red')],
 cover=dict(tag='MYTH CHECK  #4',tagcol='red',head='Your stretch makes|you *weaker*?',col='red',src='BEHM ET AL. 2016 · META-ANALYSIS'),
 caption="Does stretching before a workout make you weaker? A meta-analysis has the numbers.\nDo you stretch before or after you train?\nSource: Behm et al., Appl Physiol Nutr Metab 2016 (meta-analysis). Small, short-term effects - holds under 60 s barely matter.\nSave this for your next leg day.\n#osteoathletic #stretching #warmup #over40 #mobility")
# ---------- R11 posture ----------
S['OA-510']=dict(slug='MC5_posture',title='Myth Check #5',
 say=["You've been told your posture causes your back pain. The evidence says: not so fast.","Researchers pooled forty-one reviews on what causes low back pain.","Posture. Sitting. Lifting. Bending. Standing all day.","The result? No consensus that any of them causes it.","So why does everyone blame posture? Because you can see it.","But backs come in every shape. And pain doesn't follow the shape.","That's freeing. Your back is probably tougher than you've been told.","The best posture? Your next one. Change position often.","Save this. And stop apologizing for slouching."],
 heads=[["Posture causes|*back pain*?","red"],["*41* reviews.","ice"],["Sitting. Lifting.|*Bending*.","ice"],["*No consensus*|on cause.","amb"],["Because you can|*see* it.","amb"],["Pain doesn't follow|the *shape*.","ice"],["Tougher than|you've been *told*.","grn"],["Best posture:|your *next one*.","grn"],None],
 status=[["POSTURE","to blame?","red"],["UMBRELLA REVIEW","41 reviews","ice"],None,["CAUSE","not shown","amb"],None,None,["YOUR BACK","robust","grn"],["TRY IT","move often","grn"],None],
 ev=[["ILLUSTRATION",""],["SWAIN ET AL. 2020","J CLIN EPIDEMIOL · UMBRELLA"],None,None,None,None,None,["OUR TAKEAWAY",NMA],None],
 imgs={'spine':rd('a_spine_full.png'),'lumbar':rd('a_lumbar.png')},clips={'dl':{'src':'v_deadlift.mp4'}},
 scenes=[img('spine',0,1,[('Bad posture = pain?','red',0)]),
  paper(1,2,'J CLIN EPIDEMIOL · 2020','Relationship between work-related physical exposures and low back pain: umbrella review','SWAIN ET AL. · 41 REVIEWS',{'to':41,'sub':['REVIEWS POOLED'],'size':220}),
  cards(2,4,[('POSTURE','No consensus','amb','?',2),('SITTING · STANDING','No consensus','amb','?',2),('LIFTING · BENDING','No consensus','amb','?',3)]),
  img('lumbar',4,7,[('Every shape. Not every shape hurts.','ice',5)]),
  clip('dl',7,8,[('Change position often','grn',7)],.8),
  end(8,'MYTH CHECK',[["Best posture:",'ink'],["your *next*",'grn'],["one.",'ink']],'Save this.','SWAIN ET AL. 2020 · '+NMA,tagcol='red')],
 cover=dict(tag='MYTH CHECK  #5',tagcol='red',head='Posture causes|*back pain*?',col='red',src='SWAIN ET AL. 2020 · UMBRELLA REVIEW'),
 caption="Does bad posture cause back pain? An umbrella review of 41 reviews looked at the evidence.\nWhat were you told about your posture?\nSource: Swain et al., J Clin Epidemiol 2020 (umbrella review). No consensus that posture or physical work exposures cause low back pain.\nSave this and send it to a chronic sloucher.\n#osteoathletic #backpain #posture #over40 #mythbusting")
# ---------- R12 knuckles ----------
S['OA-511']=dict(slug='MC6_knuckles',title='Myth Check #6',
 say=["Cracking your knuckles gives you arthritis. Your grandma was wrong.","A doctor tested it on himself. For about fifty years, he cracked the knuckles of only one hand.","The other hand? Never.","At the end: no arthritis. In either hand.","One man is not a study. So researchers checked two hundred fifteen people, aged fifty to eighty-nine.","Crackers versus non-crackers: no link to hand arthritis.","That pop? Most likely a gas bubble forming in the joint fluid.","If it doesn't hurt, it's not your enemy.","Send this to the person who always tells you to stop."],
 heads=[["Knuckle cracking =|*arthritis*?","red"],["*50 years*.|One hand.","ice"],["Other hand:|*never*.","ice"],["Arthritis:|*neither* hand.","grn"],["*215* people.","ice"],["*No link*.","grn"],["The pop:|a *gas bubble*.","ice"],["Not your *enemy*.","grn"],None],
 status=[["KNUCKLES","cracking","red"],["SELF-EXPERIMENT","50 years","ice"],None,["ARTHRITIS","none","grn"],["STUDY","n = 215","ice"],["LINK","none found","grn"],None,["VERDICT","harmless","grn"],None],
 ev=[["ILLUSTRATION",""],["UNGER 1998","ARTHRITIS RHEUM · n = 1"],None,None,["DEWEBER ET AL. 2011","J AM BOARD FAM MED · n = 215"],None,["KAWCHUK ET AL. 2015","MRI · PLOS ONE"],["OUR TAKEAWAY",NMA],None],
 imgs={'hand':rd('a_hand.png')},clips={},
 scenes=[img('hand',0,2,[('Pop!','red',0)]),
  {'type':'compare','from':2,'to':4,'left':{'img':'hand','label':'CRACKED','col':'ice','at':2},'right':{'img':'hand','label':'NEVER','col':'gry','at':2},'stamps':[{'at':3,'text':'NO','sub':'ARTHRITIS EITHER SIDE','col':'grn','x':540,'y':1000}]},
  paper(4,6,'J AM BOARD FAM MED · 2011','Knuckle cracking and hand osteoarthritis','DEWEBER ET AL. · n = 215 · AGE 50-89',{'to':0,'sub':['LINK TO ARTHRITIS'],'size':220,'col':'grn'}),
  img('hand',6,8,[('Gas bubble in joint fluid','ice',6)]),
  end(8,'MYTH CHECK',[["Doesn't hurt?",'ink'],["Not your",'ink'],["*enemy*.",'grn']],'Send this to the one who says stop.','UNGER 1998 · DEWEBER 2011',tagcol='red')],
 cover=dict(tag='MYTH CHECK  #6',tagcol='red',head='Knuckle cracking =|*arthritis*?',col='red',src='DEWEBER ET AL. 2011 · n = 215'),
 caption="Does cracking your knuckles cause arthritis? One doctor tested it on himself for 50 years.\nDo you crack your knuckles?\nSource: Unger, Arthritis Rheum 1998 (n = 1, self-experiment); deWeber et al., J Am Board Fam Med 2011 (n = 215, age 50-89). No link found.\nSend this to the person who always tells you to stop.\n#osteoathletic #arthritis #jointhealth #mythbusting #over40")
# ---------- R13 sitting-rising ----------
S['OA-512']=dict(slug='TEST1_srt',title='Self-Test #1',
 say=["Can you sit on the floor and stand back up without using your hands? Try it now.","Cross your feet. Sit down. Stand back up.","Start at ten points. Lose one for every hand, knee or forearm you use. Half a point if you wobble.","Researchers tested over two thousand adults, aged fifty-one to eighty.","Then they followed them for about six years.","Every extra point was linked to a twenty-one percent lower risk of dying in that time.","That doesn't mean the test keeps you alive. It shows what strength, balance and mobility are worth together.","And all three can be trained. At any age.","What did you score? Vote in the poll."],
 heads=[["Floor to standing.|*No hands*?","ice"],["Sit. *Stand*.","ice"],["Score out of *10*.","ice"],["*2,002* adults.","ice"],["Followed *6 years*.","ice"],["+1 point:|*-21 %* risk.","grn"],["Linked, *not* proof.","amb"],["*Trainable*.|At any age.","grn"],None],
 status=[["TEST","sit-rise","ice"],None,["SCORE","0-10","ice"],["STUDY","cohort","ice"],None,["PER POINT","-21 %","grn"],["TYPE","association","amb"],["TRAINABLE","yes","grn"],None],
 ev=[["SELF-TEST","STOP IF PAINFUL"],None,None,["BRITO ET AL. 2012","EUR J PREV CARDIOL · n = 2,002"],None,None,["OBSERVATIONAL","NOT CAUSE"],["OUR TAKEAWAY",NMA],None],
 imgs={},clips={'ss':{'src':'v_sitstand.mp4'},'sq':{'src':'v_squat.mp4'}},
 scenes=[clip('ss',0,2,[('No hands?','ice',0)],.8),
  {'type':'scale','from':2,'to':3,'min':0,'max':10,'y':1150,'ticks':[[0,'0'],[2,'2'],[4,'4'],[6,'6'],[8,'8'],[10,'10']],'markers':[{'v':10,'label':'START 10','col':'grn','at':2},{'v':9,'label':'-1 PER SUPPORT','col':'amb','at':2,'from':10,'up':90}],'foot':'-0.5 FOR WOBBLE'},
  paper(3,5,'EUR J PREV CARDIOL · 2012','Ability to sit and rise from the floor as a predictor of all-cause mortality','BRITO ET AL. · AGE 51-80 · MEDIAN 6.3 YEARS',{'to':2002,'sub':['ADULTS TESTED'],'size':200}),
  {'type':'ring','from':5,'to':6,'pct':.21,'big':'-21 %','sub':['RISK OF DEATH','PER EXTRA POINT'],'col':'grn'},
  cards(6,7,[('CAUSE?','Not shown','amb','✗',6),('MARKER OF','Strength · balance · mobility','ice',None,6)]),
  clip('sq',7,8,[('Trainable at any age','grn',7)],.8),
  end(8,'SELF-TEST',[["What did",'ink'],["you *score*?",'ice'],["Vote ↑",'ink']],'Vote in the poll.','BRITO ET AL. 2012 · ASSOCIATION, NOT CAUSE')],
 cover=dict(tag='SELF-TEST  #1',head='Floor to standing.|*No hands*?',col='ice',src='BRITO ET AL. 2012 · 2,002 ADULTS'),
 caption="Sitting-rising test: can you get up off the floor without using your hands?\nTry it and vote your score in the poll.\nSource: Brito et al., Eur J Prev Cardiol 2012 (n = 2,002, age 51-80, about 6 years). Association, not causation.\nSend this to someone over 50 and compare scores.\n#osteoathletic #longevity #mobility #balance #over50",
 note='Poll sticker: "Your score?" 10 / 8-9.5 / 5-7.5 / under 5')
# ---------- R14 grip ----------
S['OA-513']=dict(slug='TEST2_grip',title='Strength Signals #1',
 say=["Your handshake might say more about your health than your blood pressure.","A study followed almost one hundred forty thousand people in seventeen countries.","Ages thirty-five to seventy. They measured one simple thing: grip strength.","Every eleven pounds weaker was linked to a sixteen percent higher risk of death.","And grip predicted death better than systolic blood pressure.","Does squeezing a ball make you live longer? We don't know that.","But grip is a window into your whole-body strength.","Carry heavy bags. Hang from a bar. Do farmer's walks.","Send this to someone with a weak handshake."],
 heads=[["Your *grip*|vs. blood pressure.","ice"],["*139,691* people.","ice"],["One measure:|*grip*.","ice"],["-11 lb grip:|*+16 %* risk.","red"],["Beat *blood pressure*.","red"],["Cause? *Unknown*.","amb"],["A *window* into|total strength.","ice"],["Carry. Hang.|*Squeeze*.","grn"],None],
 status=[["GRIP","signal?","ice"],["STUDY","PURE cohort","ice"],None,["PER 11 LB","+16 %","red"],["VS BP","stronger","red"],["TYPE","association","amb"],None,["TRY IT","carry","grn"],None],
 ev=[["ILLUSTRATION",""],["LEONG ET AL. 2015","LANCET · PURE · 17 COUNTRIES"],None,["PER 5 KG LOWER GRIP","HR 1.16 · RELATIVE"],None,["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA],None],
 imgs={'hand':rd('a_hand.png')},clips={'carry':{'src':'v_carry.mp4'}},
 scenes=[img('hand',0,1,[('Grip = signal','ice',0)]),
  paper(1,3,'THE LANCET · 2015','Prognostic value of grip strength: findings from the PURE study','LEONG ET AL. · AGE 35-70 · 17 COUNTRIES',{'to':139691,'sub':['PEOPLE'],'size':170}),
  bars(3,5,'HIGHER RISK OF DEATH PER 11 LB LESS GRIP',[row('GRIP',16,'red',3,'+# %')],25,'RELATIVE RISK · ASSOCIATION',stamps=[{'at':4,'text':'> BP','sub':'STRONGER PREDICTOR','col':'red','x':560,'y':1200}]),
  cards(5,7,[('CAUSE?','Unknown','amb','?',5),('WHAT GRIP SHOWS','Whole-body strength','ice',None,6)]),
  clip('carry',7,8,[('Carry · hang · squeeze','grn',7)],.9),
  end(8,'STRENGTH SIGNALS',[["Weak",'ink'],["*handshake*?",'ice'],["Send this.",'ink']],'Send it to them.','LEONG ET AL. 2015 · ASSOCIATION')],
 cover=dict(tag='STRENGTH SIGNALS  #1',head='Your *grip*|vs. blood pressure.',col='ice',src='LEONG ET AL. 2015 · LANCET · 139,691 PEOPLE'),
 caption="Grip strength predicted death better than blood pressure in a study of nearly 140,000 people.\nHow strong is your grip?\nSource: Leong et al., Lancet 2015 (PURE, n = 139,691, age 35-70, 17 countries). Per 5 kg (11 lb) lower grip: 16 % higher risk - relative, association not causation.\nSend this to someone with a weak handshake.\n#osteoathletic #gripstrength #longevity #strengthtraining #over40")
# ---------- R15 gait speed ----------
S['OA-514']=dict(slug='TEST3_gait',title='Self-Test #2',
 say=["How fast do you walk? It may say more about your future than you think.","Researchers pooled nine studies. Over thirty-four thousand people, aged sixty-five and older.","Their walking speed was linked to how long they lived.","About two and a half feet per second: average life expectancy for their age and sex.","About four feet per second or faster: exceptional.","Test it. Mark thirteen feet on the floor. Walk at your normal pace.","Around five seconds: average. Around three and a half: excellent.","Speed isn't the cause. It reflects your heart, lungs, muscles and nerves, all at once.","Train them, and your walk follows. Vote your time in the poll."],
 heads=[["How fast do|you *walk*?","ice"],["*34,485* people.","ice"],["Speed ↔ *lifespan*.","ice"],["2.6 ft/s:|*average*.","amb"],["3.9 ft/s+:|*exceptional*.","grn"],["Test: *13 ft*.","ice"],["5 s vs *3.3 s*.","grn"],["A *mirror*,|not a cause.","amb"],None],
 status=[["WALK","speed?","ice"],["POOLED","9 cohorts","ice"],None,["2.6 FT/S","median","amb"],["3.9 FT/S","exceptional","grn"],["TEST","13 ft","ice"],None,["TYPE","association","amb"],None],
 ev=[["ILLUSTRATION",""],["STUDENSKI ET AL. 2011","JAMA · 9 COHORTS · 65+"],None,["0.8 M/S","= 2.6 FT/S"],["1.2 M/S","= 3.9 FT/S"],["SELF-TEST","13 FT = 4 M"],None,["OBSERVATIONAL","NOT CAUSE"],None],
 imgs={},clips={'walk':{'src':'v_carry.mp4'},'step':{'src':'v_stepup.mp4'}},
 scenes=[clip('walk',0,3,[('Your normal pace','ice',0)],.8),
  {'type':'scale','from':3,'to':5,'min':1.5,'max':5,'y':1150,'ticks':[[2,'2'],[3,'3'],[4,'4'],[5,'5 ft/s']],'zones':[{'a':1.5,'b':2.6,'fill':'rgba(194,65,45,.10)','col':'red','label':'BELOW AVG','at':3},{'a':3.9,'b':5,'fill':'rgba(47,125,91,.12)','col':'grn','label':'EXCEPTIONAL','at':4}],'markers':[{'v':2.6,'label':'2.6','col':'amb','at':3},{'v':3.9,'label':'3.9','col':'grn','at':4}],'foot':'STUDENSKI ET AL. 2011 · JAMA'},
  cards(5,7,[('DISTANCE','13 ft · normal pace','ice',None,5),('~5 SECONDS','Average','amb',None,6),('~3.3 SECONDS','Excellent','grn','✓',6)]),
  cards(7,8,[('REFLECTS','Heart · lungs · muscles · nerves','ice',None,7),('CAUSE?','Not shown','amb','✗',7)]),
  end(8,'SELF-TEST',[["Your *time*",'ice'],["over 13 ft?",'ink'],["Vote ↑",'ink']],'Vote in the poll.','STUDENSKI ET AL. 2011 · ASSOCIATION')],
 cover=dict(tag='SELF-TEST  #2',head='How fast do|you *walk*?',col='ice',src='STUDENSKI ET AL. 2011 · JAMA · 34,485 PEOPLE'),
 caption="Gait speed test: how long do you need to walk 13 feet at your normal pace?\nTry it and vote your time in the poll.\nSource: Studenski et al., JAMA 2011 (9 cohorts, n = 34,485, age 65+). 0.8 m/s (2.6 ft/s) matched median life expectancy. Association, not causation.\nSend this to your parents.\n#osteoathletic #walking #longevity #healthyaging #over60",
 note='Poll sticker: "13 ft time?" under 3.5 s / 3.5-5 s / over 5 s')
# ---------- R16 push-ups ----------
S['OA-515']=dict(slug='TEST4_pushups',title='Strength Signals #2',
 say=["How many push-ups can you do? The answer might say something about your heart.","Researchers tested over eleven hundred male firefighters, average age about forty.","Then they followed them for ten years.","Men who could do more than forty push-ups had a ninety-six percent lower risk of heart events than men who managed fewer than ten.","Ninety-six percent. Sounds huge.","But look closer. Only thirty-seven heart events in total. All men. All firefighters.","So it's a signal, not a law.","Still, push-ups are a free, simple check of your fitness. Can't do ten? Start on the wall. Then a table. Then the floor.","Comment your number."],
 heads=[["Push-ups vs.|your *heart*.","ice"],["*1,104* firefighters.","ice"],["*10 years*.","ice"],["40+ vs < 10:|*-96 %*.","grn"],["Sounds *huge*.","amb"],["Only *37* events.","amb"],["A *signal*,|not a law.","amb"],["Wall. Table.|*Floor*.","grn"],None],
 status=[["PUSH-UPS","count?","ice"],["STUDY","cohort","ice"],None,["40+ VS <10","-96 %","grn"],None,["EVENTS","37","amb"],["TYPE","association","amb"],["START","wall","grn"],None],
 ev=[["ILLUSTRATION",""],["YANG ET AL. 2019","JAMA NETW OPEN · MEN ONLY"],None,["RELATIVE RISK","ASSOCIATION"],None,["SMALL EVENT COUNT","MEN · FIREFIGHTERS"],None,["OUR TAKEAWAY",NMA],None],
 imgs={'heart':rd('a_heart.png'),'shoulder':rd('a_shoulder.png')},clips={},
 scenes=[img('heart',0,1,[('How many?','ice',0)]),
  paper(1,3,'JAMA NETW OPEN · 2019','Association between push-up exercise capacity and future cardiovascular events among active adult men','YANG ET AL. · AGE ~40 · 10 YEARS',{'to':1104,'sub':['MEN TESTED'],'size':200}),
  bars(3,5,'RISK OF HEART EVENTS (RELATIVE)',[row('< 10',100,'red',3,'reference'),row('40 +',4,'grn',3,'-96 %')],100,'YANG ET AL. 2019 · MEN ONLY'),
  cards(5,7,[('HEART EVENTS','Only 37','amb','!',5),('WHO','Men · firefighters','amb',None,5),('TYPE','Association','amb',None,6)]),
  img('shoulder',7,8,[('Wall → table → floor','grn',7)]),
  end(8,'STRENGTH SIGNALS',[["Your",'ink'],["*number*?",'ice'],["Comment ↓",'ink']],'Comment your push-ups.','YANG ET AL. 2019 · ASSOCIATION')],
 cover=dict(tag='STRENGTH SIGNALS  #2',head='Push-ups vs.|your *heart*.',col='ice',src='YANG ET AL. 2019 · JAMA NETW OPEN'),
 caption="How many push-ups can you do? In one study, the number was linked to heart risk.\nComment your number.\nSource: Yang et al., JAMA Netw Open 2019 (n = 1,104 male firefighters, about 10 years). Only 37 events - association, relative risk, men only.\nSend this to a friend and compare.\n#osteoathletic #pushups #hearthealth #strengthtraining #over40")
# ---------- R18 LIFTMOR ----------
S['OA-516']=dict(slug='BONES_liftmor',title='Bones #4',
 say=["Women with low bone density are often told: don't lift heavy. This study did the opposite.","One hundred and one women, average age sixty-five, all with low bone mass.","Eight months. Two sessions a week. Thirty minutes each. Always supervised.","Deadlifts, squats, overhead presses and jumping chin-ups. Built up slowly.","The result? Spine bone density up almost three percent.","The low-intensity group? Down about one percent.","No fractures from the training. And their posture improved.","Low bone density isn't always a reason to stop. It may be a reason to start, with a coach.","Send this to a woman who needs to hear it. And talk to your doctor first."],
 heads=[["Low bone density?|*Lift heavy*.","ice"],["*101* women, ~65.","ice"],["8 months.|*2 × 30 min*.","ice"],["*Heavy*,|built up slowly.","ice"],["Spine: *+2.9 %*.","grn"],["Control: *-1.2 %*.","red"],["*No* fractures.","grn"],["A reason to *start*.","grn"],None],
 status=[["BONES","low density","red"],["STUDY","RCT","ice"],["DOSE","2 × 30 min","ice"],None,["SPINE BMD","+2.9 %","grn"],["CONTROL","-1.2 %","red"],["SAFETY","no fractures","grn"],["START","supervised","grn"],None],
 ev=[["ILLUSTRATION",""],["WATSON ET AL. 2018","JBMR · LIFTMOR RCT"],None,None,None,None,None,["TALK TO YOUR DOCTOR",NMA],None],
 imgs={'osteo':rd('a_bone_osteo.png'),'healthy':rd('a_bone_healthy.png'),'lumbar':rd('a_lumbar.png')},clips={'dl':{'src':'v_deadlift.mp4'}},
 scenes=[img('osteo',0,1,[("Don't lift heavy?",'red',0)]),
  paper(1,3,'J BONE MINER RES · 2018','High-intensity resistance and impact training improves bone in postmenopausal women with low bone mass: LIFTMOR','WATSON ET AL. · RCT · 8 MONTHS',{'to':101,'sub':['WOMEN · AGE ~65'],'size':220}),
  clip('dl',3,4,[('Supervised · progressive','ice',3)],.8),
  bars(4,6,'LUMBAR SPINE BONE DENSITY · 8 MONTHS',[row('LIFTMOR',2.9,'grn',4,'+# %',1),row('CONTROL',-1.2,'red',5,'# %',1)],4,'WATSON ET AL. 2018 · JBMR'),
  img('healthy',6,8,[('No fractures · posture improved','grn',6)]),
  end(8,'BONES',[["A reason",'ink'],["to *start*.",'grn'],["With a coach.",'ink']],'Talk to your doctor first.','WATSON ET AL. 2018 · '+NMA)],
 cover=dict(tag='BONES  #4',head='Low bone density?|*Lift heavy*.',col='ice',src='WATSON ET AL. 2018 · LIFTMOR RCT'),
 caption="Low bone density and heavy lifting: the LIFTMOR trial tested it in women around 65.\nWere you ever told not to lift with osteopenia?\nSource: Watson et al., JBMR 2018 (RCT, n = 101 postmenopausal women with low bone mass, 8 months, supervised). Talk to your doctor before starting.\nSend this to a woman who needs to hear it.\n#osteoathletic #osteoporosis #bonehealth #womenover50 #strengthtraining")
# ---------- R19 bed rest ----------
S['OA-517']=dict(slug='MUSCLE_bedrest',title='Muscle #1',
 say=["Ten days in bed can cost you more muscle than you'd believe.","Researchers put twelve healthy adults, average age sixty-seven, on bed rest. For ten days.","They lost about two pounds of muscle from their legs.","Their leg strength dropped by about sixteen percent.","In another study, younger adults lost less than one pound. In twenty-eight days.","Ten days versus four weeks. And more than twice the loss.","That's why a hospital stay can hit so hard after sixty.","If you're ever stuck in bed: move what you can, stand when you're allowed. And build strength before you need it.","Send this to someone who keeps saying they'll start next year."],
 heads=[["*10 days* in bed.","red"],["*12* healthy adults,|age ~67.","ice"],["*-2 lb*|leg muscle.","red"],["Strength *-16 %*.","red"],["Younger: *< 1 lb*|in 28 days.","ice"],["Faster. *Bigger*.","red"],["Why hospital stays|hit *hard*.","amb"],["Build it *before*.","grn"],None],
 status=[["BED REST","10 days","red"],["STUDY","n = 12","ice"],["LEG MUSCLE","-2 lb","red"],["STRENGTH","-16 %","red"],["YOUNGER","< 1 lb / 28 d","ice"],None,None,["PLAN","build early","grn"],None],
 ev=[["ILLUSTRATION",""],["KORTEBEIN ET AL. 2007","JAMA · SMALL STUDY"],None,None,["PADDON-JONES ET AL. 2004","DIFFERENT STUDY"],None,None,["OUR TAKEAWAY",NMA],None],
 imgs={'t1':rd('a_thigh_xs.png'),'t2':rd('a_thigh_xs2.png'),'fiber':rd('a_fiber.png')},clips={'ss':{'src':'v_sitstand.mp4'}},
 scenes=[img('t1',0,2,[('10 days','red',0)]),
  {'type':'compare','from':2,'to':4,'left':{'img':'t1','label':'DAY 0','col':'ice','at':2},'right':{'img':'t2','label':'DAY 10','col':'red','at':2},'stamps':[{'at':3,'text':'-16 %','sub':'LEG STRENGTH','col':'red','x':540,'y':1000}]},
  bars(4,6,'LEG MUSCLE LOST (LB)',[row('AGE ~67 · 10 D',2.1,'red',4,'~2 lb'),row('YOUNG · 28 D',0.8,'ice',4,'< 1 lb')],2.5,'KORTEBEIN 2007 · PADDON-JONES 2004'),
  img('fiber',6,7,[('After 60: harder to win back','amb',6)]),
  clip('ss',7,8,[('Build it before you need it','grn',7)],.8),
  end(8,'MUSCLE',[["Start",'ink'],["*before*",'grn'],["you need it.",'ink']],'Send this.','KORTEBEIN ET AL. 2007 · SMALL STUDY')],
 cover=dict(tag='MUSCLE  #1',head='*10 days* in bed.',col='red',src='KORTEBEIN ET AL. 2007 · JAMA'),
 caption="10 days of bed rest cost healthy older adults about 2 lb of leg muscle.\nHave you or a parent been through a long hospital stay?\nSource: Kortebein et al., JAMA 2007 (n = 12, age ~67, 10 days bed rest); comparison from Paddon-Jones et al. 2004 (younger adults, 28 days). Small studies.\nSend this to someone who keeps saying they'll start next year.\n#osteoathletic #sarcopenia #musclehealth #healthyaging #over60")
# ---------- R20 running ----------
S['OA-518']=dict(slug='MC7_running',title='Myth Check #7',
 say=["Running ruins your knees. Let's look at the numbers.","A review pooled twenty-five studies with over one hundred twenty-five thousand people.","Hip and knee arthritis in recreational runners: about three and a half percent.","In people who didn't run: about ten percent.","In elite, competitive runners: about thirteen percent.","So the casual runners did best. Not the couch.","It can't prove running protects your joints. Runners may differ in other ways.","One possible reason: joints seem to adapt to regular, moderate load.","Start slow, build up, and take pain that lingers seriously. Send this to the friend who says running wrecks your knees."],
 heads=[["Running ruins|your *knees*?","red"],["*125,810* people.","ice"],["Recreational:|*3.5 %*.","grn"],["Non-runners:|*10.2 %*.","red"],["Elite: *13.3 %*.","amb"],["Casual runners|did *best*.","grn"],["Linked, *not* proof.","amb"],["Joints *adapt*.","ice"],None],
 status=[["KNEES","ruined?","red"],["META-ANALYSIS","25 studies","ice"],["RECREATIONAL","3.5 %","grn"],["SEDENTARY","10.2 %","red"],["ELITE","13.3 %","amb"],None,["TYPE","association","amb"],["LOAD","moderate","ice"],None],
 ev=[["ILLUSTRATION",""],["ALENTORN-GELI ET AL. 2017","JOSPT · META-ANALYSIS"],None,None,None,None,["OBSERVATIONAL","NOT CAUSE"],["ONE POSSIBLE REASON",""],None],
 imgs={'knee':rd('a_knee_acl.png'),'hip':rd('a_hip.png')},clips={'run':{'src':'v_run.mp4'}},
 scenes=[clip('run',0,1,[('Bad for your knees?','red',0)],.7),
  paper(1,2,'J ORTHOP SPORTS PHYS THER · 2017','The association of recreational and competitive running with hip and knee osteoarthritis','ALENTORN-GELI ET AL. · 25 STUDIES',{'to':125810,'sub':['PEOPLE'],'size':170}),
  bars(2,6,'HIP + KNEE ARTHRITIS',[row('RECREATIONAL',3.5,'grn',2,'# %',1),row('NON-RUNNERS',10.2,'red',3,'# %',1),row('ELITE',13.3,'amb',4,'# %',1)],15,'ALENTORN-GELI ET AL. 2017',stamps=[{'at':5,'text':'COUCH','sub':'LOST','col':'red','x':760,'y':1390}]),
  img('knee',6,8,[('Moderate load · joints adapt','ice',7)]),
  end(8,'MYTH CHECK',[["Start slow.",'ink'],["*Build up*.",'grn'],["Send this.",'ink']],'Send to a running skeptic.','ALENTORN-GELI 2017 · ASSOCIATION',tagcol='red')],
 cover=dict(tag='MYTH CHECK  #7',tagcol='red',head='Running ruins|your *knees*?',col='red',src='ALENTORN-GELI ET AL. 2017 · 125,810 PEOPLE'),
 caption="Does running ruin your knees? A meta-analysis compared runners, elite athletes and non-runners.\nDo you run - or were you told not to?\nSource: Alentorn-Geli et al., JOSPT 2017 (25 studies, n = 125,810). Hip/knee arthritis 3.5 % recreational vs 10.2 % non-runners vs 13.3 % elite. Association, not causation.\nSend this to the friend who says running wrecks your knees.\n#osteoathletic #running #kneepain #arthritis #over40")
# ---------- R21 tennis arm ----------
S['OA-519']=dict(slug='BONES_tennis',title='Bones #5',
 say=["Tennis players have a secret. One arm has stronger bones than the other.","Researchers scanned both arms of female squash and tennis players.","In the upper arm, the playing side had about eighteen percent more bone.","Same person. Same genes. Same diet. Only the load was different.","Players who started young showed the biggest gap. About twenty-two percent.","But here's the hopeful part. Players who started later, even as adults, still built extra bone.","Bone listens to load. At any age.","Your bones won't get that message on the couch. Lift, jump, carry.","Follow for more on bones after forty."],
 heads=[["One arm.|*Stronger bones*.","ice"],["*Both* arms|scanned.","ice"],["Playing side:|*+18 %*.","grn"],["Same person.|Different *load*.","ice"],["Started young:|*~22 %*.","grn"],["Started *later*?|Still gained.","grn"],["Bone *listens*.","ice"],["Lift. Jump.|*Carry*.","grn"],None],
 status=[["BONE","asymmetry","ice"],["STUDY","players","ice"],["PLAYING ARM","+18 %","grn"],None,["EARLY START","~22 %","grn"],["ADULT START","still gained","grn"],None,["TRY IT","load","grn"],None],
 ev=[["ILLUSTRATION",""],["HAAPASALO ET AL.; KANNUS ET AL. 1995","FEMALE PLAYERS"],["BONE MINERAL CONTENT","UPPER ARM"],None,["KANNUS ET AL. 1995","ANN INTERN MED"],None,None,["OUR TAKEAWAY",NMA],None],
 imgs={'bone':rd('a_bone_healthy.png'),'sh':rd('a_shoulder.png'),'oc':rd('a_osteocytes.png')},clips={'carry':{'src':'v_carry.mp4'}},
 scenes=[img('sh',0,2,[('Playing arm vs. other arm','ice',0)]),
  bars(2,6,'EXTRA BONE IN PLAYING ARM',[row('ALL PLAYERS',17.8,'grn',2,'+# %',1),row('EARLY START',22,'grn',4,'~# %'),row('LATER START',9,'ice',5,'~# %')],25,'KANNUS ET AL. 1995 · ANN INTERN MED'),
  img('oc',6,7,[('Bone cells sense load','ice',6)]),
  clip('carry',7,8,[('Lift · jump · carry','grn',7)],.9),
  end(8,'BONES',[["Bone",'ink'],["*listens*",'ice'],["to load.",'ink']],'Follow for more.','KANNUS ET AL. 1995 · '+NMA)],
 cover=dict(tag='BONES  #5',head='One arm.|*Stronger bones*.',col='ice',src='KANNUS ET AL. 1995 · FEMALE PLAYERS'),
 caption="Tennis and squash players have stronger bones in their playing arm. Same person, different load.\nDid you play a racket sport?\nSource: Kannus et al., Ann Intern Med 1995; Haapasalo et al. (female squash and tennis players, bone mineral content of the arm). Later starters still gained bone.\nFollow for more on bones after 40.\n#osteoathletic #bonehealth #osteoporosis #tennis #over40")
# ---------- R22 stairs ----------
S['OA-520']=dict(slug='HEART_stairs',title='Heart #1',
 say=["The cheapest heart workout might be in your house. The stairs.","A study followed almost four hundred sixty thousand adults for about twelve years.","People who climbed more than five flights a day, about fifty steps, had around twenty percent lower risk of heart disease and stroke.","Fifty steps. Spread over a whole day.","It's an association. Stair climbers may be healthier in other ways.","But stairs combine leg strength, balance and a heart-rate spike in one minute.","Skip the elevator. Take the stairs at work. Walk up twice more at home.","Count your flights today and comment your number."],
 heads=[["Your cheapest|heart workout: *stairs*.","ice"],["*458,860* adults.","ice"],["5+ flights a day:|*-20 %* risk.","grn"],["Just *50 steps*.","grn"],["Linked, *not* proof.","amb"],["Strength. Balance.|*Heart*.","ice"],["Skip the *elevator*.","grn"],None],
 status=[["STAIRS","daily","ice"],["COHORT","UK Biobank","ice"],["5+ FLIGHTS","-20 % risk","grn"],None,["TYPE","association","amb"],None,["TRY IT","+2 flights","grn"],None],
 ev=[["ILLUSTRATION",""],["SONG ET AL. 2023","ATHEROSCLEROSIS · UK BIOBANK"],["RELATIVE RISK","HEART DISEASE + STROKE"],None,["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA],None],
 imgs={'heart':rd('a_heart.png')},clips={'step':{'src':'v_stepup.mp4'}},
 scenes=[clip('step',0,1,[('The stairs','ice',0)],.8),
  paper(1,2,'ATHEROSCLEROSIS · 2023','Daily stair climbing, disease susceptibility, and risk of atherosclerotic cardiovascular disease','SONG ET AL. · UK BIOBANK · ~12.5 YEARS',{'to':458860,'sub':['ADULTS'],'size':170}),
  {'type':'ring','from':2,'to':4,'pct':.2,'big':'-20 %','sub':['ABOUT · HEART DISEASE + STROKE','5+ FLIGHTS A DAY'],'col':'grn'},
  cards(4,5,[('TYPE','Association','amb','?',4),('CLIMBERS MAY','Be healthier anyway','amb',None,4)]),
  img('heart',5,6,[('Strength · balance · heart rate','ice',5)]),
  clip('step',6,7,[('Skip the elevator','grn',6)],.8),
  end(7,'HEART',[["Your",'ink'],["*flights*",'ice'],["today?",'ink']],'Comment your number.','SONG ET AL. 2023 · ASSOCIATION')],
 cover=dict(tag='HEART  #1',head='Your cheapest|heart workout: *stairs*.',col='ice',src='SONG ET AL. 2023 · 458,860 ADULTS'),
 caption="Climbing stairs and heart health: more than 5 flights a day was linked to about 20 % lower risk in a huge cohort.\nHow many flights do you climb on a normal day?\nSource: Song et al., Atherosclerosis 2023 (UK Biobank, n = 458,860, ~12.5 years). Relative risk, association not causation.\nSend this to someone who always takes the elevator.\n#osteoathletic #hearthealth #stairs #longevity #over40")
# ---------- R23 walking breaks ----------
S['OA-521']=dict(slug='SUGAR_walk',title='Metabolism #1',
 say=["Two minutes. That might be all it takes to blunt a blood sugar spike.","A review pooled seven studies on people who broke up long sitting.","Two to five minutes of light walking lowered blood sugar after meals by about seventeen percent, compared with sitting.","Just standing up? About nine and a half percent.","So walking beats standing. And standing beats sitting.","One possible reason: working muscles pull sugar out of your blood.","No gym. No sweat. No changing clothes.","After your next meal, walk to the mailbox and back. Or around the block.","Send this to someone who naps after lunch."],
 heads=[["*2 minutes* vs.|a sugar spike.","ice"],["*7* studies.","ice"],["Light walk:|*-17 %*.","grn"],["Standing: *-9.5 %*.","amb"],["Walk > stand|> *sit*.","grn"],["Muscles *use*|the sugar.","ice"],["No gym.|*No sweat*.","grn"],["Walk *after* meals.","grn"],None],
 status=[["BLOOD SUGAR","after meals","ice"],["REVIEW","7 studies","ice"],["WALK BREAKS","-17 %","grn"],["STANDING","-9.5 %","amb"],None,["MECHANISM","one possibility","ice"],None,["TRY IT","2-5 min","grn"],None],
 ev=[["ILLUSTRATION",""],["BUFFEY ET AL. 2022","SPORTS MED · META-ANALYSIS"],None,None,None,["ONE POSSIBLE REASON",""],None,["OUR TAKEAWAY",NMA],None],
 imgs={'fiber':rd('a_fiber.png'),'mito':rd('a_mito.png')},clips={'walk':{'src':'v_carry.mp4'}},
 scenes=[clip('walk',0,1,[('2 minutes','ice',0)],.8),
  paper(1,2,'SPORTS MEDICINE · 2022','The acute effects of interrupting prolonged sitting time in adults with standing and light-intensity walking on biomarkers of cardiometabolic health','BUFFEY ET AL. · 7 STUDIES',{'to':7,'sub':['STUDIES POOLED'],'size':220}),
  bars(2,5,'BLOOD SUGAR AFTER MEALS VS SITTING',[row('SITTING',0,'red',2,'baseline'),row('STANDING',-9.5,'amb',3,'# %',1),row('LIGHT WALK',-17,'grn',2,'# %')],20,'BUFFEY ET AL. 2022'),
  img('fiber',5,6,[('Working muscle takes up sugar','ice',5)]),
  clip('walk',6,8,[('Walk after meals','grn',7)],.8),
  end(8,'METABOLISM',[["Walk",'ink'],["*after*",'grn'],["meals.",'ink']],'Send to a post-lunch napper.','BUFFEY ET AL. 2022 · '+NMA)],
 cover=dict(tag='METABOLISM  #1',head='*2 minutes* vs.|a sugar spike.',col='ice',src='BUFFEY ET AL. 2022 · SPORTS MED'),
 caption="A short walk after meals lowered blood sugar more than standing in a meta-analysis of 7 studies.\nDo you walk after lunch or sit?\nSource: Buffey et al., Sports Med 2022 (meta-analysis, 7 studies). 2-5 min light walking breaks: about 17 % lower post-meal glucose vs sitting. Talk to your doctor if you have diabetes.\nSend this to someone who naps after lunch.\n#osteoathletic #bloodsugar #walking #metabolichealth #over40")
# ---------- R25 legs/brain ----------
S['OA-522']=dict(slug='BRAIN_legs',title='Brain #1',
 say=["Strong legs, sharper brain? A twin study suggests a link.","Researchers followed three hundred twenty-four female twins, aged forty-three to seventy-three, for ten years.","At the start, they measured leg power.","Ten years later, they tested thinking and memory.","Women with more leg power held on to their thinking skills better.","And here's the twist. In identical twin pairs, with the same genes, the twin with stronger legs had more grey matter years later.","It's still an association. But genes alone can't explain it.","One possible reason: working legs push blood and growth signals to the brain. Squats, step-ups, stairs.","Send this to your sister."],
 heads=[["Strong legs.|Sharper *brain*?","ice"],["*324* female twins.","ice"],["Leg *power*.","ice"],["10 years later:|*memory*.","ice"],["More power:|*better kept*.","grn"],["Identical twins:|more *grey matter*.","grn"],["Not just *genes*.","amb"],["Squats. Steps.|*Stairs*.","grn"],None],
 status=[["LEGS","power","ice"],["TWINS","n = 324","ice"],None,["FOLLOW-UP","10 years","ice"],["COGNITION","better kept","grn"],["GREY MATTER","more","grn"],["TYPE","association","amb"],["TRY IT","legs","grn"],None],
 ev=[["ILLUSTRATION",""],["STEVES ET AL. 2016","GERONTOLOGY · TWINS UK"],None,None,None,["MRI SUBGROUP","IDENTICAL TWINS"],["OBSERVATIONAL","NOT CAUSE"],["ONE POSSIBLE REASON",NMA],None],
 imgs={'brain':rd('a_brain.png')},clips={'jump':{'src':'v_jump.mp4'},'sq':{'src':'v_squat.mp4'}},
 scenes=[clip('jump',0,1,[('Leg power','ice',0)],.7),
  paper(1,3,'GERONTOLOGY · 2016','Kicking back cognitive ageing: leg power predicts cognitive ageing after ten years in older female twins','STEVES ET AL. · AGE 43-73',{'to':324,'sub':['FEMALE TWINS'],'size':220}),
  img('brain',3,7,[('More grey matter','grn',5)]),
  cards(6,7,[('TYPE','Association','amb','?',6),('SAME GENES','Still a difference','grn','✓',6)]),
  clip('sq',7,8,[('Squats · step-ups · stairs','grn',7)],.8),
  end(8,'BRAIN',[["Train your",'ink'],["*legs*",'ice'],["for your brain.",'ink']],'Send this to your sister.','STEVES ET AL. 2016 · ASSOCIATION')],
 cover=dict(tag='BRAIN  #1',head='Strong legs.|Sharper *brain*?',col='ice',src='STEVES ET AL. 2016 · 324 FEMALE TWINS'),
 caption="Leg power and brain aging: a 10-year twin study found a link.\nWhat's your favorite leg exercise?\nSource: Steves et al., Gerontology 2016 (n = 324 female twins, age 43-73, 10 years). Association, not causation.\nSend this to your sister.\n#osteoathletic #brainhealth #legday #healthyaging #over40")
# ---------- R05 diaphragm ----------
S['OA-523']=dict(slug='HC6_diaphragm',title='Hidden Connections #6',
 say=["Your breathing muscle is attached to your lower back. Literally.","Meet the diaphragm. The dome under your lungs.","It doesn't just float there. Two long tendons, called crura, anchor it to the front of your upper lumbar spine.","The right one reaches down to the third lumbar vertebra. The left one, to the second.","So your breathing and your spine are physically connected. With every breath, around twenty thousand times a day.","Does that mean breathing fixes back pain? We don't have strong evidence for that.","But it's a reminder: your body doesn't work in parts.","Next time you brace for a lift, breathe into your belly and sides first.","Follow for more hidden connections."],
 heads=[["Breathing muscle →|*lower back*.","ice"],["The *diaphragm*.","ice"],["Anchored by|the *crura*.","ice"],["Right: *L3*.|Left: *L2*.","ice"],["*~20,000*|breaths a day.","ice"],["Fixes back pain?|*No proof*.","amb"],["Not *in parts*.","grn"],["Breathe, then|*brace*.","grn"],None],
 status=[["DIAPHRAGM","→ spine","ice"],None,["CRURA","lumbar","ice"],["RIGHT / LEFT","L3 / L2","ice"],["BREATHS","~20,000/day","ice"],["BACK PAIN","not proven","amb"],None,["TRY IT","breathe + brace","grn"],None],
 ev=[["ILLUSTRATION",""],["STANDARD ANATOMY",""],None,["GRAY'S ANATOMY","VARIATION EXISTS"],["ROUGH ESTIMATE","12-20 PER MIN"],None,None,["OUR TAKEAWAY",NMA],None],
 imgs={'rib':rd('a_ribcage.png'),'lumbar':rd('a_lumbar.png'),'tlf':rd('a_tlfascia.png')},clips={'dl':{'src':'v_deadlift.mp4'}},
 scenes=[img('rib',0,2,[('Breath ↔ back','ice',0)]),
  img('lumbar',2,5,[('Crura → L1-L3','ice',2)]),
  cards(5,6,[('BREATHING FIXES BACK PAIN?','No strong evidence','amb','✗',5)]),
  img('tlf',6,7,[('One connected system','grn',6)]),
  clip('dl',7,8,[('Breathe into belly + sides → brace','grn',7)],.8),
  end(8,'HIDDEN CONNECTIONS',[["Your body",'ink'],["doesn't work",'ink'],["*in parts*.",'ice']],'Follow for more.','STANDARD ANATOMY · '+NMA)],
 cover=dict(tag='HIDDEN CONNECTIONS  #6',head='Breathing muscle →|*lower back*.',col='ice',src='STANDARD ANATOMY · DIAPHRAGM CRURA'),
 caption="Your diaphragm is anchored to your lumbar spine. Your breathing muscle and your lower back are physically connected.\nDid you know this one?\nSource: standard anatomy (right crus to L1-L3, left crus to L1-L2). No strong evidence that breathing exercises fix back pain.\nFollow for more hidden connections.\n#osteoathletic #anatomy #breathing #backpain #over40")
if __name__=='__main__':
    import sys,random
    only=sys.argv[1:];random.seed(29)
    for k,v in S.items():
        if only and k not in only: continue
        d=os.path.join(OUT,k);os.makedirs(d,exist_ok=True);vf=os.path.join(d,'voice_choice.txt')
        if os.path.exists(vf): v['voice']=open(vf).read().strip()
        else: v['voice']=random.choice(['fraser','fraser','fraser','arthur','arthur']);open(vf,'w').write(v['voice'])
        v['id']=k;
        assert len(v['heads'])==len(v['say'])==len(v['status'])==len(v['ev']),k
        json.dump(v,open(os.path.join(d,'spec.json'),'w'),indent=1,ensure_ascii=False);print(k,v['voice'],len(v['say']))
