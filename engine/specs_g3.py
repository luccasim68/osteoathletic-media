# 674 Haentjens hip fracture (SCENE)
V('OA-674','scene')
mk('OA-674','BONES_hipfx','BONES  #19','The 3 months after|a *hip fracture*.','red','HAENTJENS ET AL. 2010 · ANN INTERN MED',
 ["She slipped in the kitchen. A broken hip at seventy-eight.","Surgery went well. Everyone relaxed. But the riskiest part was still ahead.","Researchers pooled dozens of cohort studies of older adults with hip fractures.","They compared their risk of death with people the same age without a fracture.","In the first three months, the risk of death was almost six times higher for women. For men, almost eight times.","These are relative risks from observational data. The risk fades over time, but never fully returns to normal.","Therefore, the best fix is the fracture that never happens.","Make your home safe and train your legs. And if someone breaks a hip, push for early walking and rehab.","Send this to someone caring for an aging parent."],
 [["The 3 months after|a *hip fracture*.","red"],["The riskiest part|was *ahead*.","amb"],["Dozens of|*cohorts*.","ice"],["Fracture vs|*no fracture*.","ice"],["Women *×5.75*.|Men *×7.95*.","red"],["Fades, but|*never* fully.","amb"],["Prevent the|*first* fall.","grn"],["Safe home.|*Strong legs*.","grn"],None],
 [["HIP FRACTURE","mortality","red"],None,["META","39 cohorts","ice"],["COMPARE","same age","ice"],["3 MONTHS","×5.75 / ×7.95","red"],["LONG TERM","stays higher","amb"],None,["TRY IT","prevent","grn"],None],
 [["ILLUSTRATION",""],None,["HAENTJENS ET AL. 2010","ANN INTERN MED · META"],None,["RELATIVE HAZARD OF DEATH",""],["OBSERVATIONAL",""],None,["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png'),'osteo':rd('a_bone_osteo.png')},{'sit':{'src':'v_sitstand.mp4'}},
 [img('hip',0,2,[('Age 78','red',0)]),
  paper(2,4,'ANN INTERN MED · 2010','Meta-analysis: excess mortality after hip fracture among older women and men','HAENTJENS ET AL.',{'to':39,'sub':['COHORTS · WOMEN AND MEN'],'size':240}),
  bars(4,6,'RISK OF DEATH · FIRST 3 MO',[row('NO FRACTURE',1,'ice',4,'×1'),row('WOMEN',5.75,'red',4,'×#',2),row('MEN',7.95,'red',4,'×#',2)],9,'HAENTJENS ET AL. 2010 · RELATIVE'),
  img('osteo',6,7,[('Prevent the first fall','grn',6)]),clip('sit',7,8,[('Train your legs','grn',7)],.8),
  end(8,'BONES',[["Prevent",'ink'],["the *first* one.",'grn'],["Send this.",'ink']],'Send this.','HAENTJENS ET AL. 2010 · '+NMA,tagcol='red')],
 "Hip fracture mortality: in the first 3 months after a hip fracture, the risk of death was 5.75 times higher for women and 7.95 times for men vs same-age adults.\nHas someone in your family broken a hip?\nSource: Haentjens et al., Annals of Internal Medicine 2010 (meta-analysis, 22 cohorts of women and 17 of men). Relative risks from observational data.\nSend this to someone caring for an aging parent.\n#osteoathletic #hipfracture #falls #osteoporosis #over65",tagcol='red')

# 675 Kokkinos fitness vs statins (VERSUS)
V('OA-675','versus')
mk('OA-675','HEART_statinfit','HEART  #16','Statins|*vs fitness*.','ice','KOKKINOS ET AL. 2013 · LANCET',
 ["Statins or fitness. If you had high cholesterol, which would you bet on?","Lock in your answer. The real result is better than either.","Researchers followed ten thousand forty-three US veterans with high cholesterol, average age fifty-nine, for about ten years.","They measured fitness on a treadmill and tracked who took statins.","Highly fit people who never took statins had about half the risk of death of unfit people on statins.","It's observational, and mostly men. And statins clearly helped too.","But together was best. Among people on statins, the fittest had seventy percent lower risk than the least fit.","So the winner is both. Take your meds as prescribed, and build fitness on top. Never stop a statin without your doctor.","Send this to someone on statins who skips exercise."],
 [["Statins|*vs fitness*.","ice"],["*Lock in*|your answer.","amb"],["*10,043* veterans,|avg *59*.","ice"],["Fitness test +|*statin use*.","ice"],["Fit, no statin:|*half* the risk.","grn"],["*Observational*.|Mostly men.","amb"],["Fit + statin:|*-70 %*.","grn"],["Meds *and*|fitness.","grn"],None],
 [["CHOLESTEROL","fitness","ice"],["QUIZ","pick","amb"],["COHORT","n = 10,043","ice"],["TEST","treadmill","ice"],["HR","0.53","grn"],["TYPE","association","amb"],["FIT + STATIN","HR 0.30","grn"],["TRY IT","both","grn"],None],
 [["ILLUSTRATION",""],None,["KOKKINOS ET AL. 2013","LANCET · VETERANS"],None,["VS UNFIT ON STATINS",""],["OBSERVATIONAL","NOT CAUSE"],["VS LEAST FIT ON STATINS",""],["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},{'run':{'src':'v_run.mp4'}},
 [comp(0,2,('mito','STATINS','ice'),('heart','FITNESS','ice')),
  paper(2,4,'LANCET · 2013','Interactive effects of fitness and statin treatment on mortality risk in veterans with dyslipidaemia','KOKKINOS ET AL.',{'to':10043,'sub':['VETERANS · AVG AGE 59'],'size':180}),
  bars(4,6,'RISK OF DEATH · RELATIVE',[row('UNFIT + STATIN',1,'amb',4,'reference'),row('FIT, NO STATIN',.53,'grn',4,'HR #',2)],1.1,'KOKKINOS ET AL. 2013'),
  ring(6,7,.70,'-70 %',['FIT + STATIN','VS LEAST FIT ON STATIN'],'grn'),
  clip('run',7,8,[('Meds and fitness','grn',7)],.8),
  end(8,'HEART',[["Pills",'ink'],["*plus* fitness.",'grn'],["Send this.",'ink']],'Send this.','KOKKINOS ET AL. 2013 · ASSOCIATION')],
 "Fitness vs statins: in 10,043 veterans with high cholesterol, highly fit people not on statins had about half the risk of death of unfit people on statins.\nAre you on a statin?\nSource: Kokkinos et al., Lancet 2013 (cohort, n = 10,043, mean age 59, mostly men, ~10 years). Association, not causation. Never stop a statin without your doctor.\nSend this to someone on statins who skips exercise.\n#osteoathletic #cholesterol #statins #hearthealth #over50")

# 676 Schoenfeld rest intervals (VERSUS)
V('OA-676','versus')
mk('OA-676','MUSCLE_rest','MUSCLE  #17','Rest between sets:|*1 or 3 minutes*?','ice','SCHOENFELD ET AL. 2016 · JSCR',
 ["Rushing between sets to save time? One minute rest, or three?","Short rest feels harder, so it must work better. Pick your side.","Researchers trained twenty-one young men with lifting experience for eight weeks.","Same exercises, same sets. One group rested one minute, the other three minutes.","The winner: three minutes. More strength gained, and more thigh muscle growth.","Small study, young trained men. And total time in the gym went up.","But if you lift to build strength, short rest may be stealing reps.","On big lifts, rest two to three minutes. Use a timer, not your mood.","Send this to someone who rests thirty seconds and wonders why they're stuck."],
 [["Rest between sets:|*1 or 3 minutes*?","ice"],["Pick your|*side*.","amb"],["*21* trained|young men.","ice"],["*1 min* vs|*3 min*.","ice"],["Winner:|*3 minutes*.","grn"],["*Small* study.","amb"],["Short rest|*steals reps*.","amb"],["Big lifts:|*2-3 min*.","grn"],None],
 [["REST","sets","ice"],["QUIZ","pick","amb"],["RCT","n = 21","ice"],["DURATION","8 weeks","ice"],["3 MIN","more gains","grn"],["EVIDENCE","small","amb"],None,["TRY IT","timer","grn"],None],
 [["ILLUSTRATION",""],None,["SCHOENFELD ET AL. 2016","J STRENGTH COND RES"],None,["STRENGTH + THIGH MUSCLE",""],["YOUNG TRAINED MEN",""],None,["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'fiber':rd('a_fiber.png')},{'sq':{'src':'v_squat.mp4'}},
 [comp(0,2,('fiber','1 MINUTE','ice'),('thigh','3 MINUTES','ice')),
  paper(2,4,'J STRENGTH COND RES · 2016','Longer interset rest periods enhance muscle strength and hypertrophy in resistance-trained men','SCHOENFELD ET AL.',{'to':21,'sub':['TRAINED MEN · 8 WEEKS'],'size':240}),
  cards(4,6,[('3 MINUTES','More strength','grn','✓',4),('3 MINUTES','More thigh muscle','grn','✓',4),('1 MINUTE','Less gained','amb','~',4)]),
  img('fiber',6,7,[('Short rest steals reps','amb',6)]),clip('sq',7,8,[('Big lifts: 2-3 min','grn',7)],.7),
  end(8,'MUSCLE',[["Rest",'ink'],["*longer*.",'grn'],["Send this.",'ink']],'Send this.','SCHOENFELD ET AL. 2016 · SMALL STUDY')],
 "Rest between sets: in 21 trained men, 3-minute rest periods built more strength and thigh muscle than 1-minute rests over 8 weeks.\nHow long do you rest between sets?\nSource: Schoenfeld et al., J Strength Cond Res 2016 (RCT, n = 21 young trained men). Small study.\nSend this to someone who rests thirty seconds and wonders why they're stuck.\n#osteoathletic #strengthtraining #musclegrowth #gymtips #over40")

# 677 Holt-Lunstad social ties (MYSTERY)
V('OA-677','mystery')
mk('OA-677','LONGEVITY_social','LONGEVITY  #6','The longevity factor|*nobody tracks*.','grn','HOLT-LUNSTAD ET AL. 2010 · PLOS MED',
 ["One factor in your life predicts survival. It's not food, and it's not exercise.","You won't find it on a blood test. Doctors rarely ask about it.","Researchers pooled one hundred forty-eight studies with over three hundred thousand people.","They looked at how connected people were: friends, family, community.","People with stronger social relationships had fifty percent higher odds of survival.","These are observational studies. Healthier people may simply be more social.","But the link held across ages, sexes and starting health. Therefore, your calendar may matter as much as your training plan.","Call one friend this week. Better yet, train together.","Send this to the friend you haven't seen in too long."],
 [["The longevity factor|*nobody tracks*.","grn"],["Not on a|*blood test*.","amb"],["*148* studies,|*308,849* people.","ice"],["Friends, family,|*community*.","ice"],["Survival odds:|*+50 %*.","grn"],["*Observational*.","amb"],["Held across|*ages and sexes*.","grn"],["Call *one*|friend.","grn"],None],
 [["SOCIAL","survival","grn"],None,["META","148 studies","ice"],["MEASURE","connection","ice"],["SURVIVAL","+50 %","grn"],["TYPE","association","amb"],None,["TRY IT","call","grn"],None],
 [["ILLUSTRATION",""],None,["HOLT-LUNSTAD ET AL. 2010","PLOS MED · META"],None,["ODDS OF SURVIVAL · OR 1.50",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'heart':rd('a_heart.png')},WALK,
 [img('heart',0,2,[('Not food. Not exercise.','amb',0)]),
  paper(2,4,'PLOS MEDICINE · 2010','Social relationships and mortality risk: a meta-analytic review','HOLT-LUNSTAD ET AL.',{'to':148,'sub':['STUDIES · 308,849 PEOPLE'],'size':220}),
  ring(4,6,.5,'+50 %',['ODDS OF SURVIVAL','STRONG SOCIAL TIES'],'grn'),
  img('brain',6,7,[('Your calendar matters','grn',6)]),clip('walk',7,8,[('Train together','grn',7)],.9),
  end(8,'LONGEVITY',[["Call",'ink'],["*a friend*.",'grn'],["Send this.",'ink']],'Send this.','HOLT-LUNSTAD ET AL. 2010 · ASSOCIATION')],
 "Social connection and longevity: across 148 studies, people with stronger social relationships had 50 % higher odds of survival.\nWho do you train with?\nSource: Holt-Lunstad et al., PLOS Medicine 2010 (meta-analysis, 148 studies, n = 308,849). Association, not causation.\nSend this to the friend you haven't seen in too long.\n#osteoathletic #longevity #friendship #healthyaging #over50",tagcol='grn')

# 678 Schenkman SPARX Parkinson (SCENE)
V('OA-678','scene')
mk('OA-678','BRAIN_parkinson','BRAIN  #9',"Parkinson's:|*how hard* to train?",'grn','SCHENKMAN ET AL. 2018 · JAMA NEUROL',
 ["Parkinson's diagnosis at sixty. The doctor says, keep moving. But how hard?","Most people go gentle. The data points the other way.","Researchers enrolled one hundred twenty-eight people with early Parkinson's, aged forty to eighty, not yet on medication.","For six months: treadmill four times a week at high intensity, moderate intensity, or usual care.","In the high-intensity group, motor symptoms barely changed. Usual care got worse by about three points.","This was a phase two trial. It shows safety and a signal, not proof.","Moderate intensity didn't clearly beat usual care. So intensity seems to matter.","Parkinson's? Ask your neurologist about supervised cardio that gets you breathing hard.","Send this to someone newly diagnosed."],
 [["Parkinson's:|*how hard* to train?","grn"],["The data says|*harder*.","amb"],["*128* people,|40-80.","ice"],["*High*, moderate,|or usual care.","ice"],["High: *stable*.|Usual: *+3*.","grn"],["Phase 2.|*Not proof*.","amb"],["Intensity|*matters*.","grn"],["Ask your|*neurologist*.","grn"],None],
 [["PARKINSON'S","early","grn"],None,["RCT","n = 128","ice"],["DOSE","4×/week","ice"],["MOTOR","stable","grn"],["PHASE","2","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["SCHENKMAN ET AL. 2018","JAMA NEUROL · SPARX"],None,["MOTOR SCORE · 6 MONTHS",""],["PHASE 2 TRIAL",""],None,["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png')},{'run':{'src':'v_run.mp4'}},
 [img('brain',0,2,[('How hard?','amb',0)]),
  paper(2,4,'JAMA NEUROLOGY · 2018','Effect of high-intensity treadmill exercise on motor symptoms in patients with de novo Parkinson disease','SCHENKMAN ET AL.',{'to':128,'sub':["EARLY PARKINSON'S · 40-80"],'size':220}),
  bars(4,6,'MOTOR SCORE WORSENING',[row('HIGH INTENSITY',.3,'grn',4,'+#',1),row('USUAL CARE',3.2,'red',4,'+#',1)],4,'SCHENKMAN ET AL. 2018 · UPDRS'),
  img('brain',6,7,[('Intensity matters','grn',6)]),clip('run',7,8,[('Supervised cardio','grn',7)],.8),
  end(8,'BRAIN',[["Breathe",'ink'],["*hard*.",'grn'],["Send this.",'ink']],'Send this.','SCHENKMAN ET AL. 2018 · '+NMA)],
 "Exercise for early Parkinson's: in a phase 2 trial, high-intensity treadmill training 4 times a week kept motor symptoms stable over 6 months, while usual care worsened.\nDo you know someone with Parkinson's?\nSource: Schenkman et al., JAMA Neurology 2018 (SPARX RCT, n = 128, age 40-80). Phase 2 - a signal, not proof. Ask your neurologist.\nSend this to someone newly diagnosed.\n#osteoathletic #parkinsons #exercise #brainhealth #over50",tagcol='grn')

# 679 Andersen skiers arrhythmia (MYSTERY)
V('OA-679','mystery')
mk('OA-679','HEART_endurance','HEART  #17','More races,|*more risk*?','amb','ANDERSEN ET AL. 2013 · EUR HEART J',
 ["More races, more health. That's the idea. But the heart may have a limit.","Some of the most dedicated endurance athletes showed a strange pattern.","Swedish researchers followed fifty-two thousand seven hundred fifty-five skiers from one fifty-six-mile race.","They compared skiers with more races and faster times to those with fewer and slower.","Skiers with five or more races, and the fastest finishers, had about thirty percent higher risk of heart rhythm problems.","The outcome was rhythm problems, mostly atrial fibrillation. Not death. And it's observational.","One possible reason: years of extreme volume can stretch and remodel the heart's upper chambers.","Training a lot? Learn your pulse. Report palpitations or sudden drops in performance to your doctor.","Send this to the friend who signs up for every ultra."],
 [["More races,|*more risk*?","amb"],["A strange|*pattern*.","amb"],["*52,755*|skiers.","ice"],["More, faster|vs *fewer*.","ice"],["Rhythm problems:|*+30 %*.","red"],["Mostly *AF*.|Not death.","amb"],["One possible|*reason*.","amb"],["Know your|*pulse*.","grn"],None],
 [["ENDURANCE","rhythm","amb"],None,["COHORT","n = 52,755","ice"],["RACE","56 miles","ice"],["ARRHYTHMIA","+30 %","red"],["OUTCOME","mostly AF","amb"],None,["TRY IT","pulse","grn"],None],
 [["ILLUSTRATION",""],None,["ANDERSEN ET AL. 2013","EUR HEART J · VASALOPPET"],None,["RELATIVE RISK",""],["OBSERVATIONAL",""],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png')},{'run':{'src':'v_run.mp4'}},
 [clip('run',0,2,[('Every race?','amb',0)],.8),
  paper(2,4,'EUR HEART J · 2013','Risk of arrhythmias in 52 755 long-distance cross-country skiers','ANDERSEN ET AL.',{'to':52755,'sub':['SKIERS · 56-MILE RACE'],'size':180}),
  bars(4,6,'ARRHYTHMIA RISK · RELATIVE',[row('1 RACE',100,'ice',4,'reference'),row('5+ RACES',129,'red',4,'+29 %'),row('FASTEST',130,'red',4,'+30 %')],150,'ANDERSEN ET AL. 2013'),
  img('heart',6,7,[('One possible reason','amb',6)]),clip('run',7,8,[('Know your pulse','grn',7)],.8),
  end(8,'HEART',[["Know",'ink'],["your *pulse*.",'grn'],["Send this.",'ink']],'Send this.','ANDERSEN ET AL. 2013 · ASSOCIATION',tagcol='amb')],
 "Endurance exercise and heart rhythm: in 52,755 cross-country skiers, 5+ races or the fastest finish times were linked to about 30 % higher risk of arrhythmias, mostly atrial fibrillation.\nHow many races do you do a year?\nSource: Andersen et al., European Heart Journal 2013 (cohort, n = 52,755, Vasaloppet). Association, not causation.\nSend this to the friend who signs up for every ultra.\n#osteoathletic #hearthealth #endurance #afib #over40",tagcol='amb')

# 680 Brox fusion vs exercise (VERSUS)
V('OA-680','versus')
mk('OA-680','BACK_fusion','BACK  #22','Chronic back pain:|*fusion or exercise*?','ice','BROX ET AL. 2003 · SPINE',
 ["Spinal fusion for chronic back pain, or an intensive exercise program? Which helps more?","Surgery sounds more final. Make your guess.","Norwegian researchers randomized sixty-four people aged twenty-five to sixty, with back pain for over a year and worn discs.","Half got lumbar fusion with screws. Half got education plus an intensive daily exercise program.","After one year, disability improved equally. Success: seventy percent with surgery, seventy-six with exercise.","Small trial. And eighteen percent of surgery patients had early complications.","So it's a tie, with very different risks. Therefore, a serious exercise program deserves a full try first.","Chronic back pain? Ask for a structured, supervised exercise program before deciding on fusion.","Send this to someone who's been told fusion is their only option."],
 [["Chronic back pain:|*fusion or exercise*?","ice"],["Make your|*guess*.","amb"],["*64* patients,|25-60.","ice"],["Fusion vs|*exercise program*.","ice"],["Success:|*70 %* vs *76 %*.","grn"],["*Small* trial.|*18 %* complications.","amb"],["A tie,|*different risks*.","grn"],["Ask for a|*supervised program*.","grn"],None],
 [["BACK PAIN","chronic","ice"],["QUIZ","guess","amb"],["RCT","n = 64","ice"],["ARMS","2","ice"],["SUCCESS","70 vs 76 %","grn"],["SURGERY","18 % compl.","amb"],None,["TRY IT","program","grn"],None],
 [["ILLUSTRATION",""],None,["BROX ET AL. 2003","SPINE · RCT"],None,["INDEPENDENT OBSERVER · 1 YEAR",""],["SMALL TRIAL",""],None,["OUR TAKEAWAY",NMA]],
 {'disc':rd('a_disc.png'),'lumbar':rd('a_lumbar.png'),'spine':rd('a_spine_full.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [comp(0,2,('spine','FUSION','ice'),('lumbar','EXERCISE','ice')),
  paper(2,4,'SPINE · 2003','Randomized clinical trial of lumbar instrumented fusion and cognitive intervention and exercises in patients with chronic low back pain and disc degeneration','BROX ET AL.',{'to':64,'sub':['PATIENTS · AGE 25-60'],'size':240}),
  bars(4,6,'SUCCESS RATE · 1 YEAR',[row('FUSION',70,'ice',4,'# %'),row('EXERCISE',76,'grn',4,'# %')],90,'BROX ET AL. 2003',stamps=[stp(4.6,'TIE','DISABILITY','grn',780,1300)]),
  img('disc',6,7,[('A tie, different risks','amb',6)]),clip('dl',7,8,[('Supervised program first','grn',7)],.7),
  end(8,'BACK',[["Train",'ink'],["*before* surgery.",'grn'],["Send this.",'ink']],'Send this.','BROX ET AL. 2003 · '+NMA)],
 "Spinal fusion vs exercise for chronic low back pain: in a randomized trial, disability improved equally; success was 70 % after fusion and 76 % after exercise with education.\nHave you been offered back surgery?\nSource: Brox et al., Spine 2003 (RCT, n = 64, age 25-60, pain > 1 year with disc degeneration). Small trial; 18 % early complications after surgery. Talk to your doctor.\nSend this to someone who's been told fusion is their only option.\n#osteoathletic #backpain #spinesurgery #lowbackpain #over40")

# 681 van Duijvenbode back belts (MYTH)
V('OA-681','myth')
mk('OA-681','MC34_backbelt','MYTH CHECK  #34','Back belt|= *safe back*?','red','VAN DUIJVENBODE ET AL. 2008 · COCHRANE',
 ["Weight belt for heavy lifting at work. It protects your back. Right?","Warehouses hand them out. But do they prevent back pain?","A Cochrane review gathered seven prevention trials with fourteen thousand four hundred thirty-seven people.","They compared back supports with no support, or with lifting education.","Back supports didn't prevent back pain. And they didn't cut sick leave.","Study quality was rather low. And this is about prevention at work, not belts for max lifts in the gym.","Therefore the myth, a back belt prevents back pain? Wrong.","Your own trunk is the belt. Train carries and planks, twice a week.","Send this to someone who wears a back belt to carry groceries."],
 [["Back belt|= *safe back*?","red"],["Handed out|*everywhere*.","amb"],["*7* trials,|*14,437* people.","ice"],["Belt vs|*none*.","ice"],["Back pain:|*not prevented*.","grn"],["Low-quality|*studies*.","amb"],["Verdict:|*wrong*.","red"],["Your trunk is|the *belt*.","grn"],None],
 [["BACK BELT","prevention","red"],["CLAIM","protects","red"],["COCHRANE","7 RCTs","ice"],["COMPARE","no belt","ice"],["RESULT","no effect","grn"],["QUALITY","low","amb"],["VERDICT","wrong","red"],["TRY IT","carries","grn"],None],
 [["ILLUSTRATION",""],None,["VAN DUIJVENBODE ET AL. 2008","COCHRANE REVIEW"],None,["PREVENTION · SICK LEAVE",""],["LOW-QUALITY TRIALS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'obl':rd('a_oblique_sling.png')},WALK,
 [img('lumbar',0,2,[('Protects your back?','red',0)]),
  paper(2,4,'COCHRANE REVIEW · 2008','Lumbar supports for prevention and treatment of low back pain','VAN DUIJVENBODE ET AL.',{'to':14437,'sub':['PEOPLE · 7 PREVENTION TRIALS'],'size':180}),
  comp(4,7,('obl','BELT','ice'),('lumbar','NO BELT','ice'),stamps=[stp(4,'SAME','BACK PAIN','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]),
  clip('walk',7,8,[('Train carries','grn',7)],.9),
  end(8,'MYTH CHECK',[["Your trunk",'ink'],["*is* the belt.",'grn'],["Send this.",'ink']],'Send this.','VAN DUIJVENBODE ET AL. 2008 · '+NMA,tagcol='red')],
 "Do back belts prevent back pain? A Cochrane review of 7 prevention trials (n = 14,437) found lumbar supports no better than nothing or lifting education.\nDo you wear a back belt?\nSource: van Duijvenbode et al., Cochrane 2008 (7 prevention RCTs, n = 14,437). Trial quality was low.\nSend this to someone who wears a back belt to carry groceries.\n#osteoathletic #backpain #backbelt #mythbusting #core",tagcol='red')

# 682 Klotzbuecher prior fracture (SCENE)
V('OA-682','scene')
mk('OA-682','BONES_wrist','BONES  #20','A broken wrist|is a *warning*.','red','KLOTZBUECHER ET AL. 2000 · JBMR',
 ["A broken wrist at fifty-five. You slipped on ice. Just bad luck?","Most people get a cast, and nothing else. But that fracture carries a message.","Researchers summarized dozens of studies on what happens after a first fracture.","They compared people with a past fracture to people without one.","After a fracture, the risk of another one roughly doubled. After a spine fracture, the risk of another rose about fourfold.","These are relative risks from observational studies. Many people never break again.","But a first fracture is often the first sign of weak bones. Therefore, it should trigger a check.","Broken a bone from a simple fall after fifty? Ask your doctor for a bone density test.","Send this to someone who broke a wrist and got only a cast."],
 [["A broken wrist|is a *warning*.","red"],["Just a *cast*?","amb"],["Studies after a|*first fracture*.","ice"],["Fracture vs|*no fracture*.","ice"],["Next fracture:|*×2*.","red"],["*Relative* risk.","amb"],["Should trigger|a *check*.","amb"],["Ask for a|*bone density test*.","grn"],None],
 [["FRACTURE","warning","red"],None,["SYNTHESIS","many studies","ice"],["COMPARE","prior fracture","ice"],["RISK","×2","red"],["SPINE","×4","red"],None,["TRY IT","DXA scan","grn"],None],
 [["ILLUSTRATION",""],None,["KLOTZBUECHER ET AL. 2000","J BONE MINER RES"],None,["RELATIVE RISK",""],["OBSERVATIONAL",""],None,["OUR TAKEAWAY",NMA]],
 {'hand':rd('a_hand.png'),'osteo':rd('a_bone_osteo.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('hand',0,2,[('Just bad luck?','amb',0)]),
  paper(2,4,'J BONE MINER RES · 2000','Patients with prior fractures have an increased risk of future fractures','KLOTZBUECHER ET AL.'),
  bars(4,6,'RISK OF NEXT FRACTURE',[row('NO PAST FRACTURE',1,'ice',4,'×1'),row('PAST FRACTURE',2,'red',4,'×2'),row('PAST SPINE FX',4,'red',4,'×4')],4.5,'KLOTZBUECHER ET AL. 2000 · RELATIVE'),
  img('osteo',6,7,[('Trigger a check','amb',6)]),clip('dl',7,8,[('Ask for a bone scan','grn',7)],.7),
  end(8,'BONES',[["First break?",'ink'],["*Check* your bones.",'grn'],["Send this.",'ink']],'Send this.','KLOTZBUECHER ET AL. 2000 · '+NMA,tagcol='red')],
 "A broken wrist after 50 can be a warning: people with a prior fracture had about twice the risk of another fracture; after a spine fracture, about four times.\nHave you broken a bone after 50?\nSource: Klotzbuecher et al., J Bone Miner Res 2000 (summary and statistical synthesis of the literature). Relative risks from observational studies. Ask your doctor about a bone density test.\nSend this to someone who broke a wrist and got only a cast.\n#osteoathletic #osteoporosis #bonehealth #fracture #over50",tagcol='red')

# 683 Cauley WHI hormone therapy (MYTH)
V('OA-683','myth')
mk('OA-683','MC35_hrt','MYTH CHECK  #35','Hormone therapy|*for your bones*?','amb','CAULEY ET AL. 2003 · JAMA',
 ["Hormone therapy protects your bones. True or false?","It sounds simple. But the biggest trial on it told a more complicated story.","The Women's Health Initiative randomized sixteen thousand six hundred eight women aged fifty to seventy-nine.","Estrogen plus progestin, or a placebo, for about five years.","Hip fractures fell by thirty-three percent. All fractures, by twenty-four percent.","But the same pills raised the risk of breast cancer, stroke and blood clots. For these women, overall risk outweighed the bone benefit.","Verdict: half true. It protects bone, but it's not a bone drug for everyone.","Thinking about hormone therapy? Weigh symptoms, age and bones with your doctor.","Send this to someone deciding about hormone therapy."],
 [["Hormone therapy|*for your bones*?","amb"],["A *complicated*|story.","amb"],["*16,608* women,|50-79.","ice"],["Hormones vs|*placebo*.","ice"],["Hip fractures:|*-33 %*.","grn"],["But: breast cancer,|*stroke*, clots.","red"],["Verdict:|*half true*.","amb"],["Decide *with*|your doctor.","grn"],None],
 [["HRT","bones","amb"],["CLAIM","protects bone","amb"],["RCT","n = 16,608","ice"],["DURATION","~5 years","ice"],["HIP FX","-33 %","grn"],["RISKS","outweighed","red"],["VERDICT","half true","amb"],["TRY IT","ask doctor","grn"],None],
 [["ILLUSTRATION",""],None,["CAULEY ET AL. 2003","JAMA · WHI"],None,["HR 0.67 HIP · 0.76 ALL",""],["WHI 2002 · OVERALL RISK",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png'),'healthy':rd('a_bone_healthy.png')},WALK,
 [img('hip',0,2,[('True or false?','amb',0)]),
  paper(2,4,'JAMA · 2003',"Effects of estrogen plus progestin on risk of fracture and bone mineral density: the Women's Health Initiative randomized trial",'CAULEY ET AL.',{'to':16608,'sub':['WOMEN · AGE 50-79'],'size':180}),
  bars(4,5,'FEWER FRACTURES',[row('ALL FRACTURES',24,'ice',4,'-# %'),row('HIP FRACTURES',33,'grn',4,'-# %')],40,'CAULEY ET AL. 2003 · RELATIVE'),
  cards(5,6,[('BREAST CANCER','Higher risk','red','!',5),('STROKE','Higher risk','red','!',5),('BLOOD CLOTS','Higher risk','red','!',5)]),
  comp(6,7,('healthy','BONE','grn'),('hip','OVERALL','red'),stamps=[stp(6,'HALF TRUE','THE CLAIM','amb')]),
  clip('walk',7,8,[('Decide with your doctor','grn',7)],.9),
  end(8,'MYTH CHECK',[["Half",'ink'],["*true*.",'amb'],["Send this.",'ink']],'Send this.','CAULEY ET AL. 2003 · '+NMA,tagcol='amb')],
 "Does hormone therapy protect your bones? In the WHI trial, estrogen plus progestin cut hip fractures by 33 %, but overall risks outweighed the bone benefit for these women.\nHas hormone therapy come up for you?\nSource: Cauley et al., JAMA 2003 (WHI RCT, n = 16,608, age 50-79) and WHI 2002 principal results. Guidance today depends on age, timing and symptoms - talk to your doctor.\nSend this to someone deciding about hormone therapy.\n#osteoathletic #menopause #hormonetherapy #osteoporosis #over50",tagcol='amb')
