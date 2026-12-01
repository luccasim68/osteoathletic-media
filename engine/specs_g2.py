# 664 Reid zoledronate (SCENE)
V('OA-664','scene')
mk('OA-664','BONES_osteopenia','BONES  #18','Osteopenia?|Not just *wait and see*.','ice','REID ET AL. 2018 · NEJM',
 ["The scan says osteopenia. Not quite osteoporosis. Your doctor says, let's wait.","But many fractures happen in exactly this middle zone.","New Zealand researchers enrolled two thousand women aged sixty-five and older with osteopenia. Average age seventy-one.","Half got an infusion of zoledronate every eighteen months for six years. Half got a placebo.","Women with a fracture: one hundred twenty-two versus one hundred ninety. About a third fewer.","About fifteen women needed treatment to prevent one fracture. And it's a drug, with side effects to weigh.","Therefore, osteopenia isn't automatically a wait-and-see diagnosis.","Got an osteopenia result? Ask your doctor about your ten-year fracture risk.","Send this to someone who was told to just wait."],
 [["Osteopenia?|Not just *wait and see*.","ice"],["Many fractures|happen *here*.","amb"],["*2,000* women,|avg *71*.","ice"],["Infusion every|*18 months*.","ice"],["Fractures:|*122* vs *190*.","grn"],["NNT *15*.|Side effects.","amb"],["Not automatically|*wait*.","amb"],["Ask: *10-year*|risk.","grn"],None],
 [["BONES","osteopenia","ice"],None,["RCT","n = 2,000","ice"],["DRUG","zoledronate","ice"],["FRACTURES","HR 0.63","grn"],["NNT","15","amb"],None,["TRY IT","ask doctor","grn"],None],
 [["ILLUSTRATION",""],None,["REID ET AL. 2018","NEJM · RCT"],None,["6 YEARS · HR 0.63",""],["MEDICATION","TALK TO YOUR DOCTOR"],None,["OUR TAKEAWAY",NMA]],
 {'osteo':rd('a_bone_osteo.png'),'healthy':rd('a_bone_healthy.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('osteo',0,2,[('Wait and see?','amb',0)]),
  paper(2,4,'N ENGL J MED · 2018','Fracture prevention with zoledronate in older women with osteopenia','REID ET AL.',{'to':2000,'sub':['WOMEN · AVG AGE 71'],'size':200}),
  bars(4,6,'WOMEN WITH A FRACTURE',[row('PLACEBO',190,'red',4,'#'),row('ZOLEDRONATE',122,'grn',4,'#')],220,'REID ET AL. 2018 · 6 YEARS'),
  img('healthy',6,7,[('Not automatically wait','amb',6)]),clip('dl',7,8,[('Ask about your 10-year risk','grn',7)],.7),
  end(8,'BONES',[["Ask about",'ink'],["your *risk*.",'grn'],["Send this.",'ink']],'Send this.','REID ET AL. 2018 · '+NMA)],
 "Osteopenia treatment: in 2,000 women 65+, zoledronate every 18 months cut the number with a fracture from 190 to 122 over 6 years.\nHave you been told you have osteopenia?\nSource: Reid et al., NEJM 2018 (RCT, n = 2,000, mean age 71). About 15 women treated to prevent one fracture. Medication decisions belong with your doctor.\nSend this to someone who was told to just wait.\n#osteoathletic #osteopenia #osteoporosis #bonehealth #over60")

# 665 Bronfort neck (VERSUS)
V('OA-665','versus')
mk('OA-665','NECK_exercise','NECK  #2','Stiff neck:|*which fix*?','ice','BRONFORT ET AL. 2012 · ANN INTERN MED',
 ["Stiff neck for three weeks. Pills, spinal manipulation, or exercises at home?","Make your pick. Two of them tied.","Researchers randomized two hundred seventy-two adults with neck pain lasting two to twelve weeks.","Twelve weeks of medication, spinal manipulation, or advice plus simple home exercises.","Manipulation and home exercise came out about equal. Both did better than medication.","Adults aged eighteen to sixty-five, without serious causes of pain.","So the cheapest option, done at home, held its own.","Try slow neck turns and chin tucks, a few minutes, twice a day. See a doctor if pain spreads into your arm.","Send this to someone who wakes up with a stiff neck."],
 [["Stiff neck:|*which fix*?","ice"],["*Two* tied.","amb"],["*272* adults,|18-65.","ice"],["Pills, manipulation,|*exercise*.","ice"],["Exercise ≈|*manipulation*.","grn"],["No serious|*causes*.","amb"],["Cheapest option|*held its own*.","grn"],["Chin tucks,|*2× a day*.","grn"],None],
 [["NECK PAIN","2-12 weeks","ice"],["QUIZ","pick","amb"],["RCT","n = 272","ice"],["ARMS","3","ice"],["EXERCISE","= manipulation","grn"],["SCOPE","acute","amb"],None,["TRY IT","chin tucks","grn"],None],
 [["ILLUSTRATION",""],None,["BRONFORT ET AL. 2012","ANN INTERN MED · RCT"],None,["PAIN · UP TO 1 YEAR",""],["AGE 18-65",""],None,["OUR TAKEAWAY",NMA]],
 {'cerv':rd('a_cervical.png'),'shoulder':rd('a_shoulder.png')},{},
 [img('cerv',0,2,[('3 weeks stiff','amb',0)]),
  paper(2,4,'ANN INTERN MED · 2012','Spinal manipulation, medication, or home exercise with advice for acute and subacute neck pain','BRONFORT ET AL.',{'to':272,'sub':['ADULTS · AGE 18-65'],'size':220}),
  cards(4,6,[('MEDICATION','Least relief','amb','~',4),('MANIPULATION','More relief','grn','✓',4),('HOME EXERCISE','More relief','grn','✓',4)]),
  img('shoulder',6,7,[('Cheapest held its own','grn',6)]),img('cerv',7,8,[('Chin tucks, 2× a day','grn',7)]),
  end(8,'NECK',[["Move",'ink'],["your *neck*.",'grn'],["Send this.",'ink']],'Send this.','BRONFORT ET AL. 2012 · '+NMA)],
 "Best treatment for acute neck pain? Home exercise with advice matched spinal manipulation, and both did better than medication.\nWhat do you do for a stiff neck?\nSource: Bronfort et al., Annals of Internal Medicine 2012 (RCT, n = 272, age 18-65, neck pain 2-12 weeks). See a doctor if pain spreads into your arm.\nSend this to someone who wakes up with a stiff neck.\n#osteoathletic #neckpain #posture #exercise #over40")

# 666 Celis-Morales commute (SCENE)
V('OA-666','scene')
mk('OA-666','HEART_commute','HEART  #14','Your commute|*could count*.','grn','CELIS-MORALES ET AL. 2017 · BMJ',
 ["Same commute every day. Car, train, maybe forty minutes of sitting.","But what if that time counted as training?","UK researchers followed two hundred sixty-three thousand four hundred fifty adults, average age fifty-three, for about five years.","They compared how people got to work: car or transit, walking, or cycling.","Cycling to work was linked to a forty-one percent lower risk of death from any cause.","Walking was linked to lower heart disease only. And this is observational. Cyclists may be healthier to begin with.","Still, the commute is time you already spend. Therefore, it's the easiest place to add movement.","Can't cycle the whole way? Bike or walk the last mile, a few days a week.","Send this to a coworker who drives five minutes to work."],
 [["Your commute|*could count*.","grn"],["Sitting time|as *training*?","amb"],["*263,450* adults,|avg *53*.","ice"],["Car, walk,|or *cycle*.","ice"],["Cycling:|*-41 %* risk.","grn"],["*Observational*.","amb"],["Time you|*already* spend.","grn"],["Bike the|*last mile*.","grn"],None],
 [["COMMUTE","activity","grn"],None,["COHORT","n = 263,450","ice"],["MODES","3","ice"],["CYCLING","-41 %","grn"],["TYPE","association","amb"],None,["TRY IT","last mile","grn"],None],
 [["ILLUSTRATION",""],None,["CELIS-MORALES ET AL. 2017","BMJ · UK BIOBANK"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png')},WALK,
 [img('heart',0,2,[('40 minutes sitting','amb',0)]),
  paper(2,4,'BMJ · 2017','Association between active commuting and incident cardiovascular disease, cancer, and mortality','CELIS-MORALES ET AL.',{'to':263450,'sub':['UK ADULTS · AVG AGE 53'],'size':170}),
  ring(4,5,.41,'-41 %',['RISK OF DEATH','CYCLE COMMUTERS'],'grn'),
  cards(5,7,[('CYCLING','Lower death risk','grn','✓',5),('WALKING','Lower heart risk','ice','✓',5),('CAR / TRANSIT','Reference','amb','~',5)]),
  clip('walk',7,8,[('Bike the last mile','grn',7)],.9),
  end(8,'HEART',[["Move",'ink'],["*on the way*.",'grn'],["Send this.",'ink']],'Send this.','CELIS-MORALES ET AL. 2017 · ASSOCIATION')],
 "Cycling to work and longevity: in 263,450 UK adults, cycle commuting was linked to 41 % lower risk of death from any cause.\nHow do you get to work?\nSource: Celis-Morales et al., BMJ 2017 (UK Biobank cohort, n = 263,450, mean age 53). Association, not causation.\nSend this to a coworker who drives five minutes to work.\n#osteoathletic #cycling #hearthealth #longevity #over50",tagcol='grn')

# 667 Gordon depression (SCENE)
V('OA-667','scene')
mk('OA-667','BRAIN_mood','BRAIN  #8','Low mood?|*Lift something*.','grn','GORDON ET AL. 2018 · JAMA PSYCHIATRY',
 ["Low mood for weeks. Nothing feels worth the effort.","The last thing you want is a workout. But one kind may help more than you'd expect.","Researchers pooled thirty-three randomized trials with one thousand eight hundred seventy-seven people.","They tested strength training against control groups, and measured depressive symptoms.","Strength training clearly reduced symptoms. For about every four people who trained, one extra person improved.","But it's not a replacement for treatment. Severe depression needs professional care.","So lifting can be one tool, next to therapy or medication, not instead of it.","Start small. Two sessions a week, a few basic moves. And talk to your doctor if your mood stays low.","Send this to someone who's been feeling flat lately."],
 [["Low mood?|*Lift something*.","grn"],["One kind|may *help*.","amb"],["*33* trials,|*1,877* people.","ice"],["Strength vs|*control*.","ice"],["Symptoms down.|NNT *4*.","grn"],["Not a *replacement*|for treatment.","amb"],["One tool|*among others*.","grn"],["*2×* a week.|Start small.","grn"],None],
 [["MOOD","depression","grn"],None,["META","33 RCTs","ice"],["TRAINING","strength","ice"],["NNT","4","grn"],["SCOPE","add-on","amb"],None,["TRY IT","2× week","grn"],None],
 [["ILLUSTRATION",""],None,["GORDON ET AL. 2018","JAMA PSYCHIATRY · META"],None,["DEPRESSIVE SYMPTOMS",""],["TALK TO YOUR DOCTOR",""],None,["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'fiber':rd('a_fiber.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('brain',0,2,[('Nothing feels worth it','amb',0)]),
  paper(2,4,'JAMA PSYCHIATRY · 2018','Association of efficacy of resistance exercise training with depressive symptoms','GORDON ET AL.',{'to':33,'sub':['TRIALS · 1,877 PEOPLE'],'size':240}),
  grid(4,6,4,1,'grn','1 EXTRA IN 4 IMPROVED'),
  img('fiber',6,7,[('One tool, not the only one','amb',6)]),clip('dl',7,8,[('2× a week, start small','grn',7)],.7),
  end(8,'BRAIN',[["Lift",'ink'],["your *mood*.",'grn'],["Send this.",'ink']],'Send this.','GORDON ET AL. 2018 · '+NMA)],
 "Strength training for depression: a meta-analysis of 33 trials found resistance training reduced depressive symptoms (about 1 extra person in 4 improved).\nHas training ever lifted your mood?\nSource: Gordon et al., JAMA Psychiatry 2018 (meta-analysis, 33 RCTs, n = 1,877). Not a replacement for treatment - talk to your doctor.\nSend this to someone who's been feeling flat lately.\n#osteoathletic #mentalhealth #depression #strengthtraining #over40",tagcol='grn')

# 668 Verbeek lifting technique (MYTH)
V('OA-668','myth')
mk('OA-668','MC32_liftlegs','MYTH CHECK  #32','Lift with your legs|= *no back pain*?','red','VERBEEK ET AL. 2011 · COCHRANE',
 ["Bend your knees, keep your back straight. That's how you avoid back pain. Right?","Workplaces have taught it for decades. But does the training actually prevent anything?","A Cochrane review pooled nine randomized trials with over twenty thousand workers.","They compared lifting-technique training with no training or minor advice.","Back pain and back-related disability were no different. The training didn't prevent back pain.","Evidence quality was moderate. And this is about training courses, not whether form matters for heavy loads.","Therefore the myth, technique training protects your back? Wrong.","Build capacity instead. Train deadlifts and carries, slowly getting heavier.","Send this to someone still doing the safety-video squat."],
 [["Lift with your legs|= *no back pain*?","red"],["Taught for|*decades*.","amb"],["*9* trials,|*20,101* workers.","ice"],["Training vs|*none*.","ice"],["Back pain:|*no difference*.","grn"],["Moderate|*evidence*.","amb"],["Verdict:|*wrong*.","red"],["Build|*capacity*.","grn"],None],
 [["LIFTING","technique","red"],["CLAIM","prevents pain","red"],["COCHRANE","9 RCTs","ice"],["COMPARE","no training","ice"],["RESULT","no effect","grn"],["QUALITY","moderate","amb"],["VERDICT","wrong","red"],["TRY IT","get strong","grn"],None],
 [["ILLUSTRATION",""],None,["VERBEEK ET AL. 2011","COCHRANE REVIEW"],None,["BACK PAIN · DISABILITY",""],["MODERATE-QUALITY EVIDENCE",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'tl':rd('a_tlfascia.png')},{'dl':{'src':'v_deadlift.mp4'},'walk':{'src':'v_carry.mp4'}},
 [clip('dl',0,2,[('Back straight, knees bent','red',0)],.7),
  paper(2,4,'COCHRANE REVIEW · 2011','Manual material handling advice and assistive devices for preventing and treating back pain in workers','VERBEEK ET AL.',{'to':20101,'sub':['WORKERS · 9 TRIALS'],'size':180}),
  comp(4,7,('lumbar','TRAINED','ice'),('tl','NOT TRAINED','ice'),stamps=[stp(4,'SAME','BACK PAIN','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]),
  clip('walk',7,8,[('Build capacity','grn',7)],.9),
  end(8,'MYTH CHECK',[["Get",'ink'],["*strong*.",'grn'],["Send this.",'ink']],'Send this.','VERBEEK ET AL. 2011 · '+NMA,tagcol='red')],
 "Does lifting-technique training prevent back pain? A Cochrane review of 9 trials with 20,101 workers found no difference vs no training.\nWere you taught to lift with your legs?\nSource: Verbeek et al., Cochrane 2011 (9 RCTs, n = 20,101 workers). Moderate-quality evidence.\nSend this to someone still doing the safety-video squat.\n#osteoathletic #backpain #lifting #mythbusting #deadlift",tagcol='red')

# 669 Nedeltcheva sleep + diet (MYSTERY)
V('OA-669','mystery')
mk('OA-669','METAB_sleepdiet','METABOLISM  #8','Same diet.|*Less fat lost*.','red','NEDELTCHEVA ET AL. 2010 · ANN INTERN MED',
 ["Identical diet, identical calories. Very different fat loss.","The only thing that changed happened at night.","Researchers had ten overweight adults, average age forty-one, diet in a sleep lab for two weeks, twice.","Once with eight and a half hours in bed. Once with five and a half.","With short sleep, fat loss dropped by fifty-five percent. And loss of lean mass rose by sixty percent.","Only ten people, two weeks each. A small study, but a tightly controlled one.","One possible reason: short sleep shifts hunger hormones and how the body uses fuel.","Dieting? Protect your sleep first. Seven hours or more in bed, same schedule.","Send this to someone cutting calories and sleeping five hours."],
 [["Same diet.|*Less fat lost*.","red"],["It happened|at *night*.","amb"],["*10* adults,|avg *41*.","ice"],["*8.5 h* vs|*5.5 h* in bed.","ice"],["Fat loss:|*-55 %*.","red"],["*Small* study.","amb"],["Hunger hormones,|*fuel use*.","amb"],["*7 h+*|in bed.","grn"],None],
 [["SLEEP","diet","red"],None,["CROSSOVER","n = 10","ice"],["DURATION","14 days","ice"],["FAT LOSS","-55 %","red"],["EVIDENCE","small","amb"],None,["TRY IT","7 h+","grn"],None],
 [["ILLUSTRATION",""],None,["NEDELTCHEVA ET AL. 2010","ANN INTERN MED"],None,["FAT LOST · 14 DAYS",""],["SMALL STUDY",""],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'mito':rd('a_mito.png')},WALK,
 [img('brain',0,2,[('Only the night changed','amb',0)]),
  paper(2,4,'ANN INTERN MED · 2010','Insufficient sleep undermines dietary efforts to reduce adiposity','NEDELTCHEVA ET AL.',{'to':10,'sub':['ADULTS · CROSSOVER'],'size':240}),
  bars(4,6,'FAT LOST · POUNDS',[row('8.5 H IN BED',3.1,'grn',4,'# lb',1),row('5.5 H IN BED',1.3,'red',4,'# lb',1)],4,'NEDELTCHEVA ET AL. 2010'),
  img('mito',6,7,[('One possible reason','amb',6)]),clip('walk',7,8,[('7 hours or more','grn',7)],.9),
  end(8,'METABOLISM',[["Sleep",'ink'],["*first*.",'grn'],["Send this.",'ink']],'Send this.','NEDELTCHEVA ET AL. 2010 · SMALL STUDY',tagcol='red')],
 "Sleep and fat loss: on the same calorie-restricted diet, 5.5 hours in bed cut fat loss by 55 % vs 8.5 hours, and more lean mass was lost.\nHow much do you sleep when dieting?\nSource: Nedeltcheva et al., Annals of Internal Medicine 2010 (crossover, n = 10, mean age 41, 14 days each). Small study.\nSend this to someone cutting calories and sleeping five hours.\n#osteoathletic #sleep #fatloss #metabolism #over40",tagcol='red')

# 670 Lemmer detraining (SCENE)
V('OA-670','scene')
mk('OA-670','MUSCLE_detrain','MUSCLE  #16','3 weeks off?|Your *strength stays*.','grn','LEMMER ET AL. 2000 · MED SCI SPORTS EXERC',
 ["Three weeks of vacation. No gym. Are your gains gone?","Most people over sixty fear that. But the data is kinder.","Researchers trained eighteen young adults and twenty-three adults aged sixty-five to seventy-five for nine weeks.","Then everyone stopped completely, for thirty-one weeks.","For the first twelve weeks, strength held in every group. After thirty-one weeks, the older group had lost fourteen percent.","Young adults lost only eight percent. A small study, one leg exercise.","So older muscle loses more, but slowly. Therefore, a short break is fine. A long one isn't.","Going on vacation? Take a band, or do squats and push-ups twice a week.","Send this to someone who's afraid to take a break."],
 [["3 weeks off?|Your *strength stays*.","grn"],["The data is|*kinder*.","amb"],["*41* adults,|*9* weeks.","ice"],["Then *31 weeks*|off.","ice"],["Held for|*12 weeks*.","grn"],["Older *-14 %*.|Young *-8 %*.","amb"],["Short break: *fine*.|Long one: *not*.","amb"],["*2×* a week|on vacation.","grn"],None],
 [["DETRAINING","age","grn"],None,["STUDY","n = 41","ice"],["STOP","31 weeks","ice"],["12 WEEKS","held","grn"],["31 WEEKS","-14 % older","amb"],None,["TRY IT","2× week","grn"],None],
 [["ILLUSTRATION",""],None,["LEMMER ET AL. 2000","MED SCI SPORTS EXERC"],None,["1RM KNEE EXTENSION",""],["SMALL STUDY",""],None,["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'fiber':rd('a_fiber.png')},{'sq':{'src':'v_squat.mp4'}},
 [img('thigh',0,2,[('Gains gone?','amb',0)]),
  paper(2,4,'MED SCI SPORTS EXERC · 2000','Age and gender responses to strength training and detraining','LEMMER ET AL. · AGE 65-75 VS 20-30',{'to':31,'sub':['WEEKS WITHOUT TRAINING'],'size':240}),
  bars(4,6,'STRENGTH LOST · 31 WEEKS',[row('AGE 20-30',8,'ice',4,'-# %'),row('AGE 65-75',14,'amb',4,'-# %')],20,'LEMMER ET AL. 2000'),
  img('fiber',6,7,[('Short break is fine','grn',6)]),clip('sq',7,8,[('2× a week on vacation','grn',7)],.7),
  end(8,'MUSCLE',[["Breaks",'ink'],["are *okay*.",'grn'],["Send this.",'ink']],'Send this.','LEMMER ET AL. 2000 · SMALL STUDY')],
 "How fast do you lose strength after stopping? Strength held for 12 weeks; after 31 weeks, adults 65-75 had lost 14 %, young adults 8 %.\nWhat's your longest break from training?\nSource: Lemmer et al., Med Sci Sports Exerc 2000 (n = 41, 9 weeks training, 31 weeks detraining). Small study, one leg exercise.\nSend this to someone who's afraid to take a break.\n#osteoathletic #strengthtraining #muscle #healthyaging #over60",tagcol='grn')

# 671 Bhuva marathon (MYSTERY)
V('OA-671','mystery')
mk('OA-671','HEART_marathon','HEART  #15','First marathon:|*younger arteries*?','grn','BHUVA ET AL. 2020 · JACC',
 ["First marathon at fifty? Your arteries may come out younger.","That's not what most people expect from such a brutal race.","London researchers studied one hundred thirty-eight first-time marathon runners, aged twenty-one to sixty-nine.","They measured blood pressure and aortic stiffness before six months of training, and after the race.","Systolic blood pressure dropped by four points. And the aorta behaved about four years younger.","There was no control group, and these were healthy volunteers. Most were in their thirties.","But the biggest gains showed up in older, slower runners.","You don't need a marathon. Build up to steady runs or brisk walks, three times a week.","Send this to someone thinking about their first race."],
 [["First marathon:|*younger arteries*?","grn"],["*Not* expected.","amb"],["*138* first-timers,|21-69.","ice"],["Before vs|*after*.","ice"],["BP *-4*.|Aorta *4 y younger*.","grn"],["No control|*group*.","amb"],["Biggest gains:|*older, slower*.","grn"],["Steady runs,|*3× a week*.","grn"],None],
 [["ARTERIES","marathon","grn"],None,["STUDY","n = 138","ice"],["TRAINING","6 months","ice"],["AORTA","~4 y younger","grn"],["DESIGN","no control","amb"],None,["TRY IT","3× week","grn"],None],
 [["ILLUSTRATION",""],None,["BHUVA ET AL. 2020","J AM COLL CARDIOL"],None,["SYSTOLIC BP · AORTIC STIFFNESS",""],["NO CONTROL GROUP",""],None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png')},{'run':{'src':'v_run.mp4'}},
 [clip('run',0,2,[('First marathon at 50?','amb',0)],.8),
  paper(2,4,'J AM COLL CARDIOL · 2020','Training for a first-time marathon reverses age-related aortic stiffening','BHUVA ET AL.',{'to':138,'sub':['FIRST-TIME RUNNERS · 21-69'],'size':220}),
  cards(4,6,[('SYSTOLIC BP','-4 mmHg','grn','✓',4),('AORTIC AGE','~4 years younger','grn','✓',4)]),
  img('heart',6,7,[('Older, slower: biggest gains','grn',6)]),clip('run',7,8,[('3× a week','grn',7)],.8),
  end(8,'HEART',[["Run",'ink'],["*younger*.",'grn'],["Send this.",'ink']],'Send this.','BHUVA ET AL. 2020 · '+NMA)],
 "Marathon training and arteries: in 138 first-time runners, 6 months of training lowered systolic blood pressure by 4 mmHg and made the aorta behave about 4 years younger.\nWould you run a marathon after 50?\nSource: Bhuva et al., JACC 2020 (n = 138, age 21-69, no control group). Biggest gains in older, slower runners.\nSend this to someone thinking about their first race.\n#osteoathletic #running #hearthealth #marathon #over40",tagcol='grn')

# 672 UK FROST (VERSUS)
V('OA-672','versus')
mk('OA-672','SHOULDER_frozen','SHOULDER  #4','Frozen shoulder:|*which treatment*?','ice','RANGAN ET AL. 2020 · LANCET',
 ["Frozen shoulder. Three treatments, from gentle to surgery. Which one wins?","Most people bet on surgery. Pick yours.","A UK trial randomized five hundred three people with frozen shoulder, average age fifty-four.","Physio plus a steroid shot. Manipulation under anesthesia. Or keyhole surgery to release the capsule.","After one year, the result: no clinically important difference between the three.","But surgery had more serious side effects. And the options cost very different amounts.","Therefore, the gentlest option deserves a real chance first.","Frozen shoulder? Ask about physio plus a steroid shot before surgery.","Send this to someone who can't lift their arm overhead."],
 [["Frozen shoulder:|*which treatment*?","ice"],["*Pick* yours.","amb"],["*503* patients,|avg *54*.","ice"],["Physio, manipulation,|*surgery*.","ice"],["1 year:|*no real difference*.","grn"],["Surgery: more|*side effects*.","amb"],["Gentlest|*first*.","grn"],["Ask about|*physio + shot*.","grn"],None],
 [["SHOULDER","frozen","ice"],["QUIZ","pick","amb"],["RCT","n = 503","ice"],["ARMS","3","ice"],["12 MONTHS","similar","grn"],["SURGERY","more risk","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["RANGAN ET AL. 2020","LANCET · UK FROST"],None,["OXFORD SHOULDER SCORE",""],["SERIOUS ADVERSE EVENTS",""],None,["OUR TAKEAWAY",NMA]],
 {'shoulder':rd('a_shoulder.png'),'hand':rd('a_hand.png')},{},
 [img('shoulder',0,2,[('3 treatments','ice',0)]),
  paper(2,4,'LANCET · 2020','Management of adults with primary frozen shoulder in secondary care (UK FROST)','RANGAN ET AL.',{'to':503,'sub':['PATIENTS · AVG AGE 54'],'size':220}),
  cards(4,6,[('PHYSIO + STEROID','Similar result','grn','✓',4),('MANIPULATION','Similar result','grn','✓',4),('SURGERY','Similar, more risk','amb','!',4)]),
  img('shoulder',6,7,[('Gentlest first','grn',6)]),img('hand',7,8,[('Ask about physio + shot','grn',7)]),
  end(8,'SHOULDER',[["Gentle",'ink'],["*first*.",'grn'],["Send this.",'ink']],'Send this.','RANGAN ET AL. 2020 · '+NMA)],
 "Frozen shoulder treatment: physio plus a steroid injection, manipulation under anesthesia, and keyhole surgery gave similar results after 12 months.\nHave you had a frozen shoulder?\nSource: Rangan et al., Lancet 2020 (UK FROST RCT, n = 503, mean age 54). Surgery had more serious adverse events. Talk to your doctor.\nSend this to someone who can't lift their arm overhead.\n#osteoathletic #frozenshoulder #shoulderpain #physio #over50")

# 673 Malmivaara bed rest (MYTH)
V('OA-673','myth')
mk('OA-673','MC33_bedrest','MYTH CHECK  #33','Bad back?|*Stay in bed*?','red','MALMIVAARA ET AL. 1995 · NEJM',
 ["Bed rest for a bad back. Two days flat, then you'll heal. Right?","Doctors prescribed it for decades. But one trial in Helsinki put it to the test.","One hundred eighty-six city employees with acute low back pain. Average age thirty-nine.","Two days of bed rest, back exercises, or simply carrying on with normal activity as pain allowed.","Normal activity won. Faster recovery and fewer sick days than bed rest or exercises.","These were working adults with a new episode. Not people with red-flag symptoms.","Therefore the myth, rest a bad back in bed? Wrong.","Keep moving within comfort. Short walks, normal routine, back to work early if you can.","Send this to someone lying on the floor with back pain right now."],
 [["Bad back?|*Stay in bed*?","red"],["Prescribed for|*decades*.","amb"],["*186* employees,|avg *39*.","ice"],["Bed, exercise,|or *normal life*.","ice"],["Winner:|*normal activity*.","grn"],["New episode.|*No red flags*.","amb"],["Verdict:|*wrong*.","red"],["Keep|*moving*.","grn"],None],
 [["BACK PAIN","acute","red"],["CLAIM","bed rest","red"],["RCT","n = 186","ice"],["ARMS","3","ice"],["BEST","normal activity","grn"],["SCOPE","acute","amb"],["VERDICT","wrong","red"],["TRY IT","keep moving","grn"],None],
 [["ILLUSTRATION",""],None,["MALMIVAARA ET AL. 1995","NEJM · RCT"],None,["RECOVERY · SICK DAYS",""],["NO RED FLAGS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'spine':rd('a_spine_full.png')},WALK,
 [img('lumbar',0,2,[('2 days flat?','red',0)]),
  paper(2,4,'N ENGL J MED · 1995','The treatment of acute low back pain: bed rest, exercises, or ordinary activity?','MALMIVAARA ET AL.',{'to':186,'sub':['EMPLOYEES · HELSINKI'],'size':220}),
  comp(4,7,('spine','BED REST','red'),('lumbar','NORMAL LIFE','grn'),stamps=[stp(4,'WINNER','NORMAL ACTIVITY','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]),
  clip('walk',7,8,[('Keep moving','grn',7)],.9),
  end(8,'MYTH CHECK',[["Keep",'ink'],["*moving*.",'grn'],["Send this.",'ink']],'Send this.','MALMIVAARA ET AL. 1995 · '+NMA,tagcol='red')],
 "Bed rest for back pain? In a randomized trial, continuing ordinary activity beat 2 days of bed rest and back exercises for recovery.\nWhat do you do when your back goes out?\nSource: Malmivaara et al., NEJM 1995 (RCT, n = 186, mean age 39, acute low back pain). See a doctor for red-flag symptoms.\nSend this to someone lying on the floor with back pain right now.\n#osteoathletic #backpain #lowbackpain #mythbusting #over40",tagcol='red')
