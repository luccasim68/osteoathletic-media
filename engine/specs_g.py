from specs_f import *
for _k in [k for k in S if k<'OA-654']: del S[_k]
SH={}
def V(i,s): SH[i]=s
def comp(fr,to,l,r,stamps=None):
    d={'type':'compare','from':fr,'to':to,'left':{'img':l[0],'label':l[1],'col':l[2],'at':fr},'right':{'img':r[0],'label':r[1],'col':r[2],'at':fr}}
    if stamps: d['stamps']=stamps
    return d
def grid(fr,to,n,on,col,label): return {'type':'grid','from':fr,'to':to,'n':n,'on':on,'col':col,'label':label}
def ring(fr,to,pct,big,sub,col): return {'type':'ring','from':fr,'to':to,'pct':pct,'big':big,'sub':sub,'col':col}
WALK={'walk':{'src':'v_carry.mp4'}}

# 654 Frobell ACL (VERSUS)
V('OA-654','versus')
mk('OA-654','KNEE_acl','KNEE  #10','Torn ACL:|*surgery first*?','ice','FROBELL ET AL. 2010 · NEJM',
 ["Torn ACL. Surgery right away, or rehab first? Pick one.","Most people pick surgery. It feels like the safe choice.","Researchers in Sweden randomized one hundred twenty-one young, active adults with a fresh ACL tear.","One group got early reconstruction. The other got structured rehab, with surgery later only if needed.","After two years, knee scores were the same. And only twenty-three of fifty-nine in the rehab group ever had surgery.","These were adults aged eighteen to thirty-five. Not pro athletes, and not people over forty.","But the result held at five years too. Therefore, rehab first is a real option.","Torn ACL? Ask your surgeon about a rehab-first plan with a clear checkpoint.","Send this to someone who just tore their ACL."],
 [["Torn ACL:|*surgery first*?","ice"],["Most pick|*surgery*.","amb"],["*121* adults,|18-35.","ice"],["Early surgery vs|*rehab first*.","ice"],["Same scores.|Only *23/59* had surgery.","grn"],["Young, active.|*Not* 40+.","amb"],["Same at|*5 years*.","grn"],["Ask about|*rehab first*.","grn"],None],
 [["ACL TEAR","acute","ice"],["CHOICE","surgery?","amb"],["RCT","n = 121","ice"],["ARMS","2","ice"],["KOOS","equal","grn"],["AGE","18-35","amb"],["5 YEARS","equal","grn"],["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["FROBELL ET AL. 2010","NEJM · KANON TRIAL"],None,["KOOS4 · 2 YEARS",""],["YOUNG ACTIVE ADULTS",""],["BMJ 2013 · 5 YEARS",""],["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'thigh':rd('a_thigh_xs.png')},{'lunge':{'src':'v_lunge.mp4'}},
 [comp(0,2,('knee','SURGERY','ice'),('thigh','REHAB','ice')),
  paper(2,4,'N ENGL J MED · 2010','A randomized trial of treatment for acute anterior cruciate ligament tears','FROBELL ET AL. · KANON',{'to':121,'sub':['ADULTS · AGE 18-35'],'size':220}),
  bars(4,6,'REHAB GROUP · LATER SURGERY',[row('HAD SURGERY',23,'amb',4,'# of 59'),row('NO SURGERY',36,'grn',4,'# of 59')],59,'FROBELL ET AL. 2010',stamps=[stp(4.6,'TIE','KNEE SCORES','grn',780,1300)]),
  img('knee',6,7,[('Held at 5 years','grn',6)]),clip('lunge',7,8,[('Ask about rehab first','grn',7)],.7),
  end(8,'KNEE',[["Rehab",'ink'],["*first*?",'grn'],["Send this.",'ink']],'Send this.','FROBELL ET AL. 2010 · '+NMA)],
 "Torn ACL, surgery or rehab first? In a randomized trial, rehab with optional later surgery matched early reconstruction at 2 and 5 years, and most of the rehab group never needed surgery.\nWould you choose surgery first?\nSource: Frobell et al., NEJM 2010 (KANON RCT, n = 121, age 18-35) and BMJ 2013. Young active adults, not 40+. Talk to your surgeon.\nSend this to someone who just tore their ACL.\n#osteoathletic #acl #kneeinjury #rehab #sportsmedicine")

# 655 Fry knees past toes (MYTH)
V('OA-655','myth')
mk('OA-655','MC29_kneestoes','MYTH CHECK  #29','Knees past toes?|*Not the enemy*.','grn','FRY ET AL. 2003 · J STRENGTH COND RES',
 ["Knees past your toes when you squat? You've been told that's dangerous.","But blocking the knee has a cost. The load has to go somewhere.","A lab study filmed seven trained men squatting their body weight, two ways.","A free squat, or a squat with the knees held back behind the toes.","Holding the knees back cut knee load by about twenty percent. But hip load rose more than tenfold.","Seven young men, one lab session. The load just moved, it didn't vanish.","Therefore the myth, knees past toes is always bad? Wrong.","Let your knees travel forward naturally. Heels down, slow and controlled.","Send this to someone who squats like a folding chair."],
 [["Knees past toes?|*Not the enemy*.","grn"],["Myth: knees|*behind toes*.","red"],["*7* trained men.","ice"],["Free vs|*restricted*.","ice"],["Knee *-22 %*.|Hip *×10*.","amb"],["The load|*moved*.","amb"],["Verdict:|*wrong*.","red"],["Let knees|*travel*.","grn"],None],
 [["SQUAT","knees","red"],["CLAIM","behind toes","red"],["LAB","n = 7","ice"],["COMPARE","2 squats","ice"],["HIP TORQUE","×10","amb"],["EVIDENCE","small lab","amb"],["VERDICT","wrong","red"],["TRY IT","natural","grn"],None],
 [["ILLUSTRATION",""],None,["FRY ET AL. 2003","J STRENGTH COND RES"],None,["STATIC TORQUE",""],["SMALL LAB STUDY",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'hip':rd('a_hip.png')},{'sq':{'src':'v_squat.mp4'}},
 [clip('sq',0,2,[('Knees past toes?','red',0)],.6),
  paper(2,4,'J STRENGTH COND RES · 2003','Effect of knee position on hip and knee torques during the barbell squat','FRY ET AL.',{'to':7,'sub':['TRAINED MEN'],'size':240}),
  bars(4,6,'HIP TORQUE · NM',[row('FREE SQUAT',28,'ice',4,'#'),row('KNEES HELD BACK',303,'red',4,'#')],320,'FRY ET AL. 2003 · STATIC TORQUE'),
  comp(6,7,('knee','KNEE','grn'),('hip','HIP','red'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('sq',7,8,[('Let knees travel','grn',7)],.6),
  end(8,'MYTH CHECK',[["Knees",'ink'],["can *travel*.",'grn'],["Send this.",'ink']],'Send this.','FRY ET AL. 2003 · '+NMA,tagcol='red')],
 "Should knees go past your toes when you squat? Holding them back cut knee torque by about 22 % but raised hip torque more than tenfold.\nWhere do your knees go when you squat?\nSource: Fry et al., J Strength Cond Res 2003 (lab study, n = 7 trained men). Small study - the load shifts, it doesn't disappear.\nSend this to someone who squats like a folding chair.\n#osteoathletic #squat #kneepain #mythbusting #strengthtraining",tagcol='red')

# 656 Mubanga dogs (SCENE)
V('OA-656','scene')
mk('OA-656','LONGEVITY_dog','LONGEVITY  #4','Living alone|*with a dog*.','grn','MUBANGA ET AL. 2017 · SCI REP',
 ["Six a.m., rain, and the dog wants out. You go anyway.","That walk might count for more than you think.","Swedish researchers followed three point four million adults aged forty to eighty for up to twelve years.","They compared dog owners with people who had no dog.","In people living alone, owning a dog was linked to a thirty-three percent lower risk of death.","In bigger households, the link was smaller, about eleven percent. And healthier people may simply choose dogs.","But the pattern fits what dogs demand: daily walks, routine, and company.","No dog? Borrow the habit. A walk outside at the same time every day.","Send this to someone who walks their dog in any weather."],
 [["Living alone|*with a dog*.","grn"],["More than|*a walk*?","amb"],["*3.4 M* adults,|40-80.","ice"],["Dog vs|*no dog*.","ice"],["Living alone:|*-33 %* risk.","grn"],["Bigger homes: *-11 %*.|Association.","amb"],["Walks, routine,|*company*.","grn"],["Same walk,|*same time*.","grn"],None],
 [["DOGS","survival","grn"],None,["COHORT","3.4 million","ice"],["COMPARE","owners","ice"],["SINGLE","-33 %","grn"],["TYPE","association","amb"],None,["TRY IT","daily walk","grn"],None],
 [["ILLUSTRATION",""],None,["MUBANGA ET AL. 2017","SCI REP · SWEDEN"],None,["ALL-CAUSE DEATH · HR 0.67","RELATIVE"],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},WALK,
 [clip('walk',0,2,[('Rain or not','ice',0)],.9),
  paper(2,4,'SCIENTIFIC REPORTS · 2017','Dog ownership and the risk of cardiovascular disease and death - a nationwide cohort study','MUBANGA ET AL.',{'to':12,'sub':['YEARS · 3.4 MILLION ADULTS'],'size':240}),
  ring(4,5,.33,'-33 %',['RISK OF DEATH','LIVING ALONE'],'grn'),
  bars(5,7,'LOWER RISK OF DEATH',[row('LIVING ALONE',33,'grn',5,'-# %'),row('BIGGER HOUSEHOLD',11,'amb',5,'-# %')],40,'MUBANGA ET AL. 2017 · ASSOCIATION'),
  clip('walk',7,8,[('Same walk, same time','grn',7)],.9),
  end(8,'LONGEVITY',[["Walk",'ink'],["*every* day.",'grn'],["Send this.",'ink']],'Send this.','MUBANGA ET AL. 2017 · ASSOCIATION')],
 "Dog owners living alone: in 3.4 million Swedish adults, owning a dog was linked to a 33 % lower risk of death over up to 12 years.\nDo you have a dog?\nSource: Mubanga et al., Scientific Reports 2017 (cohort, n = 3.4 million, age 40-80). Association, not causation - healthier people may choose dogs.\nSend this to someone who walks their dog in any weather.\n#osteoathletic #longevity #dogs #walking #over50",tagcol='grn')

# 657 Nadler heat wrap (VERSUS)
V('OA-657','versus')
mk('OA-657','BACK_heat','BACK  #21','Back pain:|*pills or heat*?','amb','NADLER ET AL. 2002 · SPINE',
 ["Back pain this morning. Do you reach for pills, or a heat wrap?","Pick one before you hear the result.","Researchers randomized three hundred seventy-one adults with acute low back pain, aged eighteen to fifty-five.","A low-level heat wrap, eight hours a day, versus ibuprofen or acetaminophen.","The winner: the heat wrap. It gave more pain relief than either pill.","The study was funded by the wrap's maker, and it covered only the first few days.","But heat is cheap, simple, and safe for most people.","Try gentle heat, about one hundred four degrees, then walk. Never sleep on a heating pad.","Send this to someone who just threw out their back."],
 [["Back pain:|*pills or heat*?","amb"],["*Pick one*.","amb"],["*371* adults,|18-55.","ice"],["Heat wrap vs|*2 pills*.","ice"],["Winner:|*heat wrap*.","grn"],["Maker-funded.|*Short* study.","amb"],["Cheap and|*simple*.","grn"],["Heat *104 °F*,|then *walk*.","grn"],None],
 [["BACK PAIN","acute","amb"],["QUIZ","pick one","amb"],["RCT","n = 371","ice"],["HEAT","8 h/day","ice"],["PAIN RELIEF","heat best","grn"],["FUNDING","industry","amb"],None,["TRY IT","heat + walk","grn"],None],
 [["ILLUSTRATION",""],None,["NADLER ET AL. 2002","SPINE · RCT"],None,["PAIN RELIEF · DAYS 1-4",""],["MANUFACTURER-FUNDED",""],None,["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'tl':rd('a_tlfascia.png')},WALK,
 [comp(0,2,('lumbar','PILLS','ice'),('tl','HEAT','amb')),
  paper(2,4,'SPINE · 2002','Continuous low-level heat wrap therapy provides more efficacy than ibuprofen and acetaminophen for acute low back pain','NADLER ET AL.',{'to':371,'sub':['ADULTS · AGE 18-55'],'size':220}),
  cards(4,6,[('HEAT WRAP','Most relief','grn','✓',4),('IBUPROFEN','Less relief','amb','~',4),('ACETAMINOPHEN','Less relief','amb','~',4)]),
  img('tl',6,7,[('Cheap and simple','grn',6)]),clip('walk',7,8,[('Heat, then walk','grn',7)],.9),
  end(8,'BACK',[["Heat,",'ink'],["*then* move.",'grn'],["Send this.",'ink']],'Send this.','NADLER ET AL. 2002 · '+NMA)],
 "Heat wrap vs painkillers for acute low back pain: a continuous low-level heat wrap gave more pain relief than ibuprofen or acetaminophen.\nHeat or ice for your back?\nSource: Nadler et al., Spine 2002 (RCT, n = 371, age 18-55, acute low back pain). Manufacturer-funded, short follow-up. Don't sleep on a heating pad.\nSend this to someone who just threw out their back.\n#osteoathletic #backpain #lowbackpain #painrelief #over40",tagcol='amb')

# 658 Cappuccio sleep duration (MYSTERY)
V('OA-658','mystery')
mk('OA-658','SLEEP_long','SLEEP  #1','More sleep,|*more risk*?','amb','CAPPUCCIO ET AL. 2010 · SLEEP',
 ["Sleeping nine hours sounds healthy. The data tells a stranger story.","Short sleep was risky, as expected. But it wasn't the riskiest group.","Researchers pooled sixteen studies with over one point three million people, followed for up to twenty-five years.","They compared short and long sleepers with people sleeping six to eight hours.","Short sleep was linked to a twelve percent higher risk of death. Long sleep, nine hours or more, to thirty percent.","This is association. Long sleep is likely a sign of hidden illness, not the cause.","Therefore, if you suddenly need much more sleep, that's worth a check-up.","Aim for a steady six to eight hours. Same wake-up time every day.","Send this to someone who sleeps ten hours and still feels tired."],
 [["More sleep,|*more risk*?","amb"],["Short sleep:|not the *worst*.","amb"],["*16* studies,|*1.3 M* people.","ice"],["Short, long|vs *6-8 h*.","ice"],["Short *+12 %*.|Long *+30 %*.","red"],["Likely a *sign*,|not a cause.","amb"],["Sudden change?|*Check-up*.","amb"],["Steady|*6-8 hours*.","grn"],None],
 [["SLEEP","duration","amb"],None,["META","16 studies","ice"],["REFERENCE","6-8 h","ice"],["LONG SLEEP","+30 %","red"],["TYPE","association","amb"],None,["TRY IT","fixed wake","grn"],None],
 [["ILLUSTRATION",""],None,["CAPPUCCIO ET AL. 2010","SLEEP · META-ANALYSIS"],None,["RELATIVE RISK OF DEATH",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'heart':rd('a_heart.png')},WALK,
 [img('brain',0,2,[('9 hours = healthy?','amb',0)]),
  paper(2,4,'SLEEP · 2010','Sleep duration and all-cause mortality: a systematic review and meta-analysis of prospective studies','CAPPUCCIO ET AL.',{'to':16,'sub':['STUDIES · 1.3 MILLION PEOPLE'],'size':240}),
  bars(4,6,'RISK OF DEATH VS 6-8 H',[row('SHORT SLEEP',12,'amb',4,'+# %'),row('9 H OR MORE',30,'red',4,'+# %')],40,'CAPPUCCIO ET AL. 2010 · RELATIVE'),
  img('heart',6,7,[('Sudden change? Check-up','amb',6)]),clip('walk',7,8,[('Same wake-up time','grn',7)],.9),
  end(8,'SLEEP',[["Steady",'ink'],["*6-8* hours.",'grn'],["Send this.",'ink']],'Send this.','CAPPUCCIO ET AL. 2010 · ASSOCIATION',tagcol='amb')],
 "Is sleeping too much bad for you? In 1.3 million people, sleeping 9+ hours was linked to 30 % higher risk of death, short sleep to 12 %.\nHow many hours do you sleep?\nSource: Cappuccio et al., Sleep 2010 (meta-analysis, 16 studies, n = 1.38 million). Association, not causation - long sleep may signal illness.\nSend this to someone who sleeps ten hours and still feels tired.\n#osteoathletic #sleep #longevity #healthyaging #over40",tagcol='amb')

# 659 Oja racket sports (MYSTERY)
V('OA-659','mystery')
mk('OA-659','LONGEVITY_racket','LONGEVITY  #5','The sport linked|to the *longest life*.','grn','OJA ET AL. 2017 · BJSM',
 ["Which sport was linked to the longest life? It's not running.","Not cycling either. And not the gym.","Researchers followed eighty thousand three hundred six British adults, average age fifty-two, for about nine years.","They compared people who played different sports with people who didn't.","Racket sports came out on top: forty-seven percent lower risk of death. Swimming, twenty-eight. Aerobics, twenty-seven.","It's observational. Racket players may be wealthier and more social. And running didn't show a clear link here.","But one possible reason fits: racket sports mix sprinting, balance, and other people.","Find a doubles partner. Tennis, badminton, or pickleball once a week.","Send this to your tennis partner."],
 [["The sport linked|to the *longest life*.","grn"],["Not cycling.|Not the *gym*.","amb"],["*80,306* adults,|avg *52*.","ice"],["Sport vs|*no sport*.","ice"],["Racket sports:|*-47 %*.","grn"],["*Observational*.","amb"],["Sprint, balance,|*people*.","grn"],["Find a|*doubles partner*.","grn"],None],
 [["SPORT","longevity","grn"],None,["COHORT","n = 80,306","ice"],["FOLLOW-UP","~9 years","ice"],["RACKET","-47 %","grn"],["TYPE","association","amb"],None,["TRY IT","doubles","grn"],None],
 [["ILLUSTRATION",""],None,["OJA ET AL. 2017","BR J SPORTS MED"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'shoulder':rd('a_shoulder.png')},{'run':{'src':'v_run.mp4'},'jump':{'src':'v_jump.mp4'}},
 [clip('run',0,2,[('Not running','amb',0)],.8),
  paper(2,4,'BR J SPORTS MED · 2017','Associations of specific types of sports and exercise with all-cause and cardiovascular-disease mortality','OJA ET AL.',{'to':80306,'sub':['ADULTS · AVG AGE 52'],'size':180}),
  bars(4,6,'LOWER RISK OF DEATH',[row('RACKET SPORTS',47,'grn',4,'-# %'),row('SWIMMING',28,'ice',4,'-# %'),row('AEROBICS',27,'ice',4,'-# %')],55,'OJA ET AL. 2017 · RELATIVE'),
  img('shoulder',6,7,[('Sprint, balance, people','grn',6)]),clip('jump',7,8,[('Find a doubles partner','grn',7)],.8),
  end(8,'LONGEVITY',[["Grab",'ink'],["a *racket*.",'grn'],["Send this.",'ink']],'Send this.','OJA ET AL. 2017 · ASSOCIATION')],
 "Best sport for a longer life? In 80,306 adults, racket sports were linked to 47 % lower risk of death, swimming 28 %, aerobics 27 %.\nWhat's your sport?\nSource: Oja et al., Br J Sports Med 2017 (cohort, n = 80,306, mean age 52). Association, not causation.\nSend this to your tennis partner.\n#osteoathletic #longevity #tennis #pickleball #over50",tagcol='grn')

# 660 Li tai ji quan (VERSUS)
V('OA-660','versus')
mk('OA-660','FALLS_taichi','FALLS  #2','Fewer falls:|*tai chi or stretching*?','ice','LI ET AL. 2018 · JAMA INTERN MED',
 ["Fall prevention class. Tai chi, or a stretching program? Which cuts falls more?","Most people guess they're about the same. Choose yours.","Researchers in Oregon enrolled six hundred seventy adults aged seventy and older, all with a high risk of falling.","Twice a week, one hour, for six months: a tai chi program, a mixed exercise class, or stretching.","The winner: tai chi. Fifty-eight percent fewer falls than stretching, and thirty-one percent fewer than mixed exercise.","This was a specific program, taught by trained instructors.","But you don't need perfection. Slow weight shifts are the core of it.","Look for a tai chi class for balance near you. Two hours a week.","Send this to someone who's afraid of falling."],
 [["Fewer falls:|*tai chi or stretching*?","ice"],["*Choose*.","amb"],["*670* adults,|*70+*.","ice"],["*2×* a week,|6 months.","ice"],["Tai chi:|*-58 %* falls.","grn"],["Trained|*instructors*.","amb"],["Slow|*weight shifts*.","grn"],["*2 hours*|a week.","grn"],None],
 [["FALLS","70+","ice"],["QUIZ","choose","amb"],["RCT","n = 670","ice"],["DOSE","2×60 min","ice"],["FALLS","-58 %","grn"],["PROGRAM","specific","amb"],None,["TRY IT","tai chi","grn"],None],
 [["ILLUSTRATION",""],None,["LI ET AL. 2018","JAMA INTERN MED · RCT"],None,["FALL RATE",""],["TAI JI QUAN PROGRAM",""],None,["OUR TAKEAWAY",NMA]],
 {'ankle':rd('a_ankle.png'),'hip':rd('a_hip.png'),'thigh':rd('a_thigh_xs.png')},{'step':{'src':'v_stepup.mp4'}},
 [comp(0,2,('hip','TAI CHI','ice'),('thigh','STRETCHING','ice')),
  paper(2,4,'JAMA INTERN MED · 2018','Effectiveness of a therapeutic tai ji quan intervention vs a multimodal exercise intervention to prevent falls among older adults at high risk of falling','LI ET AL. · AGE 70+',{'to':670,'sub':['OLDER ADULTS'],'size':220}),
  bars(4,6,'FEWER FALLS WITH TAI CHI',[row('VS MIXED EXERCISE',31,'ice',4,'-# %'),row('VS STRETCHING',58,'grn',4,'-# %')],70,'LI ET AL. 2018',stamps=[stp(4.6,'WINNER','TAI CHI','grn',780,1300)]),
  img('ankle',6,7,[('Slow weight shifts','grn',6)]),clip('step',7,8,[('2 hours a week','grn',7)],.8),
  end(8,'FALLS',[["Slow",'ink'],["*and steady*.",'grn'],["Send this.",'ink']],'Send this.','LI ET AL. 2018 · '+NMA)],
 "Tai chi for fall prevention: in adults 70+ at high fall risk, a tai ji quan program cut falls by 58 % vs stretching and 31 % vs mixed exercise.\nHave you tried tai chi?\nSource: Li et al., JAMA Internal Medicine 2018 (RCT, n = 670, age 70+, 2 x 60 min/week for 24 weeks). Specific program with trained instructors.\nSend this to someone who's afraid of falling.\n#osteoathletic #falls #taichi #balance #over70")

# 661 Pope stretching recruits (MYTH)
V('OA-661','myth')
mk('OA-661','MC30_prestretch','MYTH CHECK  #30','Stretch before|you run?','red','POPE ET AL. 2000 · MED SCI SPORTS EXERC',
 ["Stretch before you run, or you'll get hurt. Right?","It's one of the oldest rules in sports. But the army put it to a real test.","Researchers randomized one thousand five hundred thirty-eight male army recruits in Australia.","Half stretched their leg muscles before every training session for twelve weeks. Half didn't.","Injury risk was almost identical. About five percent lower, well within chance.","These were young men in basic training. Older adults may differ.","Therefore the myth, stretching before exercise prevents injury? Wrong. Fitness predicted injury far better.","Warm up instead. Five minutes of easy movement that looks like your workout.","Send this to someone who stretches cold before every run."],
 [["Stretch before|you run?","red"],["The *oldest* rule.","amb"],["*1,538*|recruits.","ice"],["Stretch vs|*no stretch*.","ice"],["Injury risk:|*no difference*.","grn"],["Young men.|*Army* training.","amb"],["Verdict:|*wrong*.","red"],["*Warm up*|instead.","grn"],None],
 [["STRETCHING","injury","red"],["CLAIM","prevents injury","red"],["RCT","n = 1,538","ice"],["DURATION","12 weeks","ice"],["HR","0.95","grn"],["POPULATION","young men","amb"],["VERDICT","wrong","red"],["TRY IT","warm-up","grn"],None],
 [["ILLUSTRATION",""],None,["POPE ET AL. 2000","MED SCI SPORTS EXERC"],None,["HAZARD RATIO 0.95","NOT SIGNIFICANT"],["ARMY RECRUITS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'ach':rd('a_achilles.png')},{'run':{'src':'v_run.mp4'},'lunge':{'src':'v_lunge.mp4'}},
 [clip('lunge',0,2,[('Stretch first?','red',0)],.6),
  paper(2,4,'MED SCI SPORTS EXERC · 2000','A randomized trial of preexercise stretching for prevention of lower-limb injury','POPE ET AL.',{'to':1538,'sub':['ARMY RECRUITS'],'size':200}),
  comp(4,7,('thigh','STRETCH','ice'),('ach','NO STRETCH','ice'),stamps=[stp(4,'TIE','INJURY RISK','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]),
  clip('run',7,8,[('Warm up instead','grn',7)],.8),
  end(8,'MYTH CHECK',[["Warm up.",'ink'],["Don't *just* stretch.",'grn'],["Send this.",'ink']],'Send this.','POPE ET AL. 2000 · '+NMA,tagcol='red')],
 "Does stretching before exercise prevent injury? In 1,538 army recruits, pre-exercise stretching did not meaningfully reduce lower-limb injuries.\nDo you stretch before training?\nSource: Pope et al., Med Sci Sports Exerc 2000 (RCT, n = 1,538 male recruits, 12 weeks). Young men in basic training.\nSend this to someone who stretches cold before every run.\n#osteoathletic #stretching #injuryprevention #running #mythbusting",tagcol='red')

# 662 Guermazi MRI (MYSTERY)
V('OA-662','mystery')
mk('OA-662','KNEE_mri','KNEE  #11','Clean X-ray.|*Messy MRI*.','amb','GUERMAZI ET AL. 2012 · BMJ',
 ["Your knee X-ray is clean. The MRI is not. Should you worry?","Here's what researchers found when they scanned knees that looked perfect on X-ray.","They studied seven hundred ten people over fifty, average age sixty-two, with no arthritis on X-ray.","Every knee got an MRI. Some people had knee pain. Many had none.","Eighty-nine percent had at least one abnormality. Cartilage wear, bone marrow spots, meniscus changes.","And these findings showed up whether or not the knee hurt.","Therefore, an MRI finding alone isn't a diagnosis. Many are normal signs of age.","Judge your knee by function. Can you climb stairs, squat, and walk without pain?","Send this to someone who panicked over their MRI report."],
 [["Clean X-ray.|*Messy MRI*.","amb"],["Perfect knees,|*scanned*.","ice"],["*710* people,|avg *62*.","ice"],["Pain or|*no pain*.","ice"],["*89 %* had|findings.","red"],["With or|*without pain*.","amb"],["Not a|*diagnosis*.","grn"],["Judge by|*function*.","grn"],None],
 [["KNEE","MRI","amb"],None,["STUDY","n = 710","ice"],["X-RAY","normal","ice"],["MRI","89 % findings","red"],["PAIN","unrelated","amb"],None,["TRY IT","function","grn"],None],
 [["ILLUSTRATION",""],None,["GUERMAZI ET AL. 2012","BMJ · CROSS-SECTIONAL"],None,["ANY MRI ABNORMALITY",""],["CROSS-SECTIONAL",""],None,["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'osteo':rd('a_bone_osteo.png')},{'step':{'src':'v_stepup.mp4'}},
 [img('knee',0,2,[('Should you worry?','amb',0)]),
  paper(2,4,'BMJ · 2012','Prevalence of abnormalities in knees detected by MRI in adults without knee osteoarthritis','GUERMAZI ET AL.',{'to':710,'sub':['ADULTS 50+ · NORMAL X-RAY'],'size':220}),
  grid(4,6,10,9,'red','9 IN 10 HAD FINDINGS'),
  img('osteo',6,7,[('Not a diagnosis','grn',6)]),clip('step',7,8,[('Judge by function','grn',7)],.8),
  end(8,'KNEE',[["Function",'ink'],["*over* findings.",'grn'],["Send this.",'ink']],'Send this.','GUERMAZI ET AL. 2012 · '+NMA,tagcol='amb')],
 "Knee MRI findings after 50: in 710 people with normal X-rays, 89 % had MRI abnormalities, whether their knee hurt or not.\nHas an MRI report ever scared you?\nSource: Guermazi et al., BMJ 2012 (cross-sectional, n = 710, age 50+, mean 62). A finding is not a diagnosis - talk to your doctor.\nSend this to someone who panicked over their MRI report.\n#osteoathletic #kneepain #mri #osteoarthritis #over50",tagcol='amb')

# 663 Grgic failure (MYTH)
V('OA-663','myth')
mk('OA-663','MC31_failure','MYTH CHECK  #31','Every set|to *failure*?','red','GRGIC ET AL. 2022 · J SPORT HEALTH SCI',
 ["No pain, no gain. Every set to failure, or it doesn't count.","But failure has a cost: more fatigue, more soreness, longer recovery.","Researchers pooled fifteen studies that compared training to failure with stopping short.","Same exercises, just a few reps left in the tank versus none.","For strength and for muscle size, the results were similar.","Most studies were in young adults. Very low reps left may still matter for size.","Therefore the myth, you must hit failure to grow? Wrong.","Stop most sets with one to three good reps left. Clean form to the last rep.","Send this to someone who trains until they collapse."],
 [["Every set|to *failure*?","red"],["Failure has|a *cost*.","amb"],["*15* studies.","ice"],["Failure vs|*reps left*.","ice"],["Strength, size:|*similar*.","grn"],["Mostly|*young* adults.","amb"],["Verdict:|*wrong*.","red"],["*1-3* reps|left.","grn"],None],
 [["FAILURE","myth","red"],["CLAIM","must fail","red"],["META","15 studies","ice"],["COMPARE","reps left","ice"],["RESULT","similar","grn"],["EVIDENCE","young adults","amb"],["VERDICT","wrong","red"],["TRY IT","1-3 left","grn"],None],
 [["ILLUSTRATION",""],None,["GRGIC ET AL. 2022","J SPORT HEALTH SCI"],None,["STRENGTH + HYPERTROPHY",""],["MOSTLY YOUNG ADULTS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'fiber':rd('a_fiber.png'),'thigh':rd('a_thigh_xs.png')},{'dl':{'src':'v_deadlift.mp4'},'sq':{'src':'v_squat.mp4'}},
 [clip('dl',0,2,[('Until you collapse?','red',0)],.7),
  paper(2,4,'J SPORT HEALTH SCI · 2022','Effects of resistance training performed to repetition failure or non-failure on muscular strength and hypertrophy','GRGIC ET AL.',{'to':15,'sub':['STUDIES'],'size':240}),
  comp(4,7,('fiber','FAILURE','ice'),('thigh','1-3 LEFT','grn'),stamps=[stp(4,'TIE','STRENGTH + SIZE','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]),
  clip('sq',7,8,[('1-3 reps left','grn',7)],.7),
  end(8,'MYTH CHECK',[["Leave",'ink'],["*1-3* in the tank.",'grn'],["Send this.",'ink']],'Send this.','GRGIC ET AL. 2022 · '+NMA,tagcol='red')],
 "Do you need to train to failure? A meta-analysis of 15 studies found similar strength and muscle gains with or without going to failure.\nDo you train to failure?\nSource: Grgic et al., J Sport Health Sci 2022 (meta-analysis, 15 studies). Mostly young adults.\nSend this to someone who trains until they collapse.\n#osteoathletic #strengthtraining #musclegrowth #mythbusting #over40",tagcol='red')

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'specs_g2.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'specs_g3.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'specs_g4.py')).read())

if __name__=='__main__':
    import sys,random,collections
    only=sys.argv[1:]
    ids=sorted(S);random.seed(6540);vv=['fraser']*27+['arthur']*13;random.shuffle(vv);VM=dict(zip(ids,vv))
    print(len(ids),collections.Counter(SH.values()))
    f1=[S[k]['say'][0].split()[0].lower() for k in ids];print('dup first words',[w for w,c in collections.Counter(f1).items() if c>1])
    for k,v in S.items():
        if only and k not in only: continue
        d=os.path.join(OUT,k);os.makedirs(d,exist_ok=True);vf=os.path.join(d,'voice_choice.txt')
        if os.path.exists(vf): v['voice']=open(vf).read().strip()
        else: v['voice']=VM[k];open(vf,'w').write(v['voice'])
        v['id']=k;v['shape']=SH.get(k)
        json.dump(v,open(os.path.join(d,'spec.json'),'w'),indent=1,ensure_ascii=False);print(k,v['voice'],len(' '.join(v['say'])))
