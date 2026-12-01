from specs_g import *
for _k in [k for k in S if k<'OA-694']: del S[_k]
SH.clear()
IM=lambda **k:{a:rd(f'a_{b}.png') for a,b in k.items()}
C=lambda **k:{a:{'src':f'v_{b}.mp4'} for a,b in k.items()}

# 694 Deyle PT vs steroid (VERSUS)
V('OA-694','versus')
mk('OA-694','KNEE_ptvsshot','KNEE  #12','Knee arthritis:|*shot or physio*?','ice','DEYLE ET AL. 2020 · NEJM',
 ["Knee arthritis flare. A cortisone shot, or physical therapy? Pick one.","The shot works fast. So most people pick the shot.","Army doctors randomized one hundred fifty-six patients with knee arthritis, average age fifty-six.","One group got steroid injections. The other got physical therapy, about twelve visits.","After one year, the physical therapy group had clearly less pain and better function.","The injection group still improved. And this was one military health system, without blinding.","But physical therapy is used far less than the shot. Therefore, ask for it.","Knee arthritis? Ask your doctor for a physical therapy referral before another shot.","Send this to someone with stiff, sore knees."],
 [["Knee arthritis:|*shot or physio*?","ice"],["Most pick|the *shot*.","amb"],["*156* patients,|avg *56*.","ice"],["Steroid shot vs|*physio*.","ice"],["1 year:|*physio wins*.","grn"],["Both improved.|*Not blinded*.","amb"],["Physio is|*underused*.","grn"],["Ask for a|*referral*.","grn"],None],
 [["KNEE OA","flare","ice"],["QUIZ","pick","amb"],["RCT","n = 156","ice"],["ARMS","2","ice"],["WOMAC","37 vs 56","grn"],["DESIGN","open-label","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["DEYLE ET AL. 2020","NEJM · RCT"],None,["WOMAC AT 1 YEAR","LOWER IS BETTER"],["NOT BLINDED",""],None,["OUR TAKEAWAY",NMA]],
 IM(knee='knee_acl',thigh='thigh_xs'),C(step='stepup'),
 [comp(0,2,('knee','SHOT','ice'),('thigh','PHYSIO','ice')),
  paper(2,4,'N ENGL J MED · 2020','Physical therapy versus glucocorticoid injection for osteoarthritis of the knee','DEYLE ET AL.',{'to':156,'sub':['PATIENTS · AVG AGE 56'],'size':220}),
  bars(4,6,'WOMAC SCORE · 1 YEAR',[row('STEROID SHOT',55.8,'amb',4,'#',1),row('PHYSIO',37.0,'grn',4,'#',1)],70,'DEYLE ET AL. 2020 · LOWER = BETTER',stamps=[stp(4.6,'WINNER','PHYSIO','grn',780,1300)]),
  img('thigh',6,7,[('Physio is underused','grn',6)]),clip('step',7,8,[('Ask for a referral','grn',7)],.8),
  end(8,'KNEE',[["Ask for",'ink'],["*physio*.",'grn'],["Send this.",'ink']],'Send this.','DEYLE ET AL. 2020 · '+NMA)],
 "Knee osteoarthritis: physical therapy vs cortisone shot. After 1 year, the physical therapy group had less pain and better function (WOMAC 37.0 vs 55.8).\nHave you had a knee injection?\nSource: Deyle et al., NEJM 2020 (RCT, n = 156, mean age 56). Not blinded. Talk to your doctor.\nSend this to someone with stiff, sore knees.\n#osteoathletic #kneepain #osteoarthritis #physicaltherapy #over50")

# 695 Tanaka HRmax (MYTH)
V('OA-695','myth')
mk('OA-695','MC39_hrmax','MYTH CHECK  #39','220 minus age?|*Outdated*.','red','TANAKA ET AL. 2001 · JACC',
 ["Two hundred twenty minus your age. That's your max heart rate. Right?","It's on every treadmill. But it came from a handful of studies with few older people.","Researchers pooled three hundred fifty-one studies with eighteen thousand seven hundred twelve adults.","Then they tested the result again in a lab with over five hundred people.","The better formula: two hundred eight, minus point seven times your age. At seventy, that's nine beats higher.","Any formula is an average. Your real max can be ten beats off either way.","Therefore the myth, two-twenty minus age fits everyone? Wrong, especially after fifty.","Use two-oh-eight minus point seven times age. Or just use how hard it feels.","Send this to someone who trains by heart rate zones."],
 [["220 minus age?|*Outdated*.","red"],["Few *older*|people tested.","amb"],["*351* studies,|*18,712* adults.","ice"],["Checked in|the *lab*.","ice"],["*208 - 0.7 × age*.","grn"],["±10 beats|*either way*.","amb"],["Verdict:|*wrong*.","red"],["Or use|*how it feels*.","grn"],None],
 [["MAX HR","formula","red"],["CLAIM","220 - age","red"],["META","351 studies","ice"],["LAB","n = 514","ice"],["NEW","208 - 0.7×age","grn"],["ERROR","±10 bpm","amb"],["VERDICT","wrong","red"],["TRY IT","new formula","grn"],None],
 [["ILLUSTRATION",""],None,["TANAKA ET AL. 2001","J AM COLL CARDIOL"],None,["MAX HEART RATE AT AGE 70",""],["AVERAGES ONLY",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),C(run='run'),
 [clip('run',0,2,[('220 minus age?','red',0)],.8),
  paper(2,4,'J AM COLL CARDIOL · 2001','Age-predicted maximal heart rate revisited','TANAKA ET AL.',{'to':18712,'sub':['ADULTS · 351 STUDIES'],'size':180}),
  bars(4,6,'MAX HEART RATE AT 70',[row('220 - AGE',150,'red',4,'# bpm'),row('208 - 0.7 × AGE',159,'grn',4,'# bpm')],180,'TANAKA ET AL. 2001'),
  comp(6,7,('mito','OLD','red'),('heart','NEW','grn'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('run',7,8,[('Or use how it feels','grn',7)],.8),
  end(8,'MYTH CHECK',[["208 minus",'ink'],["*0.7 × age*.",'grn'],["Send this.",'ink']],'Send this.','TANAKA ET AL. 2001 · '+NMA,tagcol='red')],
 "Max heart rate formula: 220 minus age is outdated. A meta-analysis of 351 studies (n = 18,712) found 208 - 0.7 x age fits better, especially for older adults.\nDo you train with heart rate zones?\nSource: Tanaka et al., JACC 2001 (meta-analysis + lab study, n = 514). Individual max heart rate can still differ by about 10 bpm.\nSend this to someone who trains by heart rate zones.\n#osteoathletic #heartrate #cardio #mythbusting #over50",tagcol='red')

# 696 Kujala twins (MYSTERY)
V('OA-696','mystery')
mk('OA-696','LONGEVITY_twins','LONGEVITY  #8','Same genes.|*Different fate*.','grn','KUJALA ET AL. 1998 · JAMA',
 ["Identical twins. Same genes, same childhood. Only one of them exercises.","So who lives longer? Genes should make it a tie.","Finnish researchers followed nearly sixteen thousand healthy twins aged twenty-five to sixty-four.","They looked closely at twin pairs where one twin died earlier than the other.","Twins who exercised regularly had less than half the odds of dying first, compared with sedentary twins.","It's observational, and exercise was self-reported back in nineteen seventy-five.","But twins share genes and upbringing. Therefore, genes alone don't explain the benefit.","Don't blame your genes. Get thirty minutes of brisk activity, six days a month or more.","Send this to your sibling."],
 [["Same genes.|*Different fate*.","grn"],["Genes should|make it a *tie*.","amb"],["*15,902*|twins.","ice"],["Twin vs|*twin*.","ice"],["Exercisers:|odds *0.44*.","grn"],["*Observational*.","amb"],["Not just|*genes*.","grn"],["*30 min*,|6× a month.","grn"],None],
 [["TWINS","survival","grn"],None,["COHORT","n = 15,902","ice"],["DESIGN","co-twin","ice"],["ODDS","0.44","grn"],["TYPE","association","amb"],None,["TRY IT","30 min","grn"],None],
 [["ILLUSTRATION",""],None,["KUJALA ET AL. 1998","JAMA · FINNISH TWINS"],None,["ODDS OF DEATH · CO-TWIN",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',brain='brain'),WALK,
 [img('heart',0,2,[('Same genes','amb',0)]),
  paper(2,4,'JAMA · 1998','Relationship of leisure-time physical activity and mortality: the Finnish twin cohort','KUJALA ET AL.',{'to':15902,'sub':['HEALTHY TWINS · 25-64'],'size':180}),
  bars(4,6,'ODDS OF DEATH VS SEDENTARY TWIN',[row('SEDENTARY',1,'amb',4,'1.00'),row('OCCASIONAL',.66,'ice',4,'#',2),row('REGULAR',.44,'grn',4,'#',2)],1.1,'KUJALA ET AL. 1998 · CO-TWIN'),
  img('brain',6,7,[('Not just genes','grn',6)]),clip('walk',7,8,[('30 min, 6x a month','grn',7)],.9),
  end(8,'LONGEVITY',[["Genes",'ink'],["*aren't* fate.",'grn'],["Send this.",'ink']],'Send this.','KUJALA ET AL. 1998 · ASSOCIATION')],
 "Exercise vs genes: in nearly 16,000 Finnish twins, regular exercisers had less than half the odds of dying first compared with their sedentary co-twins (OR 0.44).\nDo you exercise more than your sibling?\nSource: Kujala et al., JAMA 1998 (Finnish Twin Cohort, n = 15,902, age 25-64). Association, not causation.\nSend this to your sibling.\n#osteoathletic #longevity #genetics #exercise #over40",tagcol='grn')

# 697 Clemson LiFE (SCENE)
V('OA-697','scene')
mk('OA-697','FALLS_life','FALLS  #3','Fall prevention|*without a gym*.','grn','CLEMSON ET AL. 2012 · BMJ',
 ["No gym, no class, no equipment. Can you still prevent falls?","She waits for the kettle every morning. Those three minutes could count.","Australian researchers enrolled three hundred seventeen adults aged seventy and older who had fallen recently.","One group built balance and strength moves into daily routines. Like standing on one leg while waiting.","Over one year, that group had one hundred seventy-two falls. The control group had two hundred twenty-four.","That's thirty-one percent fewer falls. Trained staff taught the moves at home.","But no extra time was needed. Therefore, daily life becomes the training.","Stand on one leg at the counter. Squat to the lowest shelf. Every day.","Send this to someone who says they're too old for the gym."],
 [["Fall prevention|*without a gym*.","grn"],["The kettle|*counts*.","amb"],["*317* adults,|*70+*.","ice"],["Moves built into|*daily life*.","ice"],["Falls:|*172* vs *224*.","grn"],["*-31 %*.|Taught at home.","amb"],["Daily life|*= training*.","grn"],["One leg|at the *counter*.","grn"],None],
 [["FALLS","70+","grn"],None,["RCT","n = 317","ice"],["PROGRAM","LiFE","ice"],["FALLS","-31 %","grn"],["DELIVERY","home visits","amb"],None,["TRY IT","daily moves","grn"],None],
 [["ILLUSTRATION",""],None,["CLEMSON ET AL. 2012","BMJ · LiFE TRIAL"],None,["FALLS IN 12 MONTHS",""],["IRR 0.69",""],None,["OUR TAKEAWAY",NMA]],
 IM(ankle='ankle',hip='hip'),C(sit='sitstand',step='stepup'),
 [img('ankle',0,2,[('No gym needed','amb',0)]),
  paper(2,4,'BMJ · 2012','Integration of balance and strength training into daily life activity to reduce rate of falls in older people (the LiFE study)','CLEMSON ET AL.',{'to':317,'sub':['ADULTS 70+ · RECENT FALLS'],'size':220}),
  bars(4,6,'FALLS IN 12 MONTHS',[row('CONTROL',224,'amb',4,'#'),row('STRUCTURED',193,'ice',4,'#'),row('LiFE AT HOME',172,'grn',4,'#')],240,'CLEMSON ET AL. 2012'),
  img('hip',6,7,[('Daily life = training','grn',6)]),clip('sit',7,8,[('One leg at the counter','grn',7)],.8),
  end(8,'FALLS',[["Train",'ink'],["*while* you live.",'grn'],["Send this.",'ink']],'Send this.','CLEMSON ET AL. 2012 · '+NMA)],
 "Fall prevention without a gym: in 317 adults 70+, building balance and strength moves into daily routines cut falls by 31% (172 vs 224 falls in a year).\nWhere could you add a balance move today?\nSource: Clemson et al., BMJ 2012 (LiFE RCT, n = 317, age 70+, recent falls). Taught by trained staff at home.\nSend this to someone who says they're too old for the gym.\n#osteoathletic #falls #balance #healthyaging #over70",tagcol='grn')

# 698 Friedman ED back pain (VERSUS)
V('OA-698','versus')
mk('OA-698','BACK_opioid','BACK  #23','Back pain:|*add an opioid*?','ice','FRIEDMAN ET AL. 2015 · JAMA',
 ["Back pain in the ER. Painkiller alone, or add an opioid or muscle relaxant?","More medicine sounds like more relief. Make your pick.","Researchers randomized three hundred twenty-three adults with acute low back pain in a New York emergency room.","Everyone got naproxen. Plus either a placebo, a muscle relaxant, or oxycodone with acetaminophen.","After one week and after three months: no difference in pain or function.","Side effects were more common with the extra drugs. And this was one emergency room.","So the extra pills added risk, not relief.","Acute back pain? Ask whether a simple anti-inflammatory and gentle movement is enough.","Send this to someone who just got sent home with three prescriptions."],
 [["Back pain:|*add an opioid*?","ice"],["Make your|*pick*.","amb"],["*323* adults|in the ER.","ice"],["+ placebo, relaxant,|or *opioid*.","ice"],["1 week, 3 months:|*no difference*.","grn"],["More *side effects*.","amb"],["Risk,|not *relief*.","amb"],["Keep it|*simple*.","grn"],None],
 [["BACK PAIN","acute","ice"],["QUIZ","pick","amb"],["RCT","n = 323","ice"],["ARMS","3","ice"],["RESULT","no difference","grn"],["HARMS","more","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["FRIEDMAN ET AL. 2015","JAMA · RCT"],None,["DISABILITY · 1 WEEK + 3 MONTHS",""],["SINGLE CENTER",""],None,["OUR TAKEAWAY",NMA]],
 IM(lumbar='lumbar',tl='tlfascia'),WALK,
 [comp(0,2,('lumbar','1 PILL','ice'),('tl','2 PILLS','ice')),
  paper(2,4,'JAMA · 2015','Naproxen with cyclobenzaprine, oxycodone/acetaminophen, or placebo for treating acute low back pain','FRIEDMAN ET AL.',{'to':323,'sub':['ADULTS · AGE 21-64'],'size':220}),
  cards(4,6,[('+ PLACEBO','Same result','grn','✓',4),('+ MUSCLE RELAXANT','Same, more side effects','amb','!',4),('+ OPIOID','Same, more side effects','amb','!',4)]),
  img('tl',6,7,[('Risk, not relief','amb',6)]),clip('walk',7,8,[('Keep it simple','grn',7)],.9),
  end(8,'BACK',[["Less",'ink'],["*is* more.",'grn'],["Send this.",'ink']],'Send this.','FRIEDMAN ET AL. 2015 · '+NMA)],
 "Acute low back pain: adding an opioid or a muscle relaxant to naproxen did not improve pain or function at 1 week or 3 months, but caused more side effects.\nWhat were you given for back pain?\nSource: Friedman et al., JAMA 2015 (RCT, n = 323, age 21-64, emergency department). Single center. Talk to your doctor.\nSend this to someone who just got sent home with three prescriptions.\n#osteoathletic #backpain #lowbackpain #opioids #over40")

# 699 Pontzer metabolism (MYTH)
V('OA-699','myth')
mk('OA-699','MC40_metabolism','MYTH CHECK  #40','Metabolism|slows at *40*?','red','PONTZER ET AL. 2021 · SCIENCE',
 ["After forty, your metabolism slows down. Everyone knows that.","It's the go-to excuse for middle-age weight gain. But nobody had measured it at scale.","Researchers measured daily calorie burn in six thousand four hundred twenty-one people, aged eight days to ninety-five years, in twenty-nine countries.","They used a gold-standard method and adjusted for body size.","From age twenty to sixty, metabolism stayed flat. The decline started only after sixty.","This is calories per body size. Losing muscle or moving less still lowers what you burn.","Therefore the myth, metabolism crashes at forty? Wrong.","Protect what you control. Keep your muscle, keep moving, watch the portions.","Send this to someone who blames their metabolism."],
 [["Metabolism|slows at *40*?","red"],["The go-to|*excuse*.","amb"],["*6,421* people,|*29* countries.","ice"],["Gold-standard|*method*.","ice"],["Flat from|*20 to 60*.","grn"],["Muscle and|movement *still count*.","amb"],["Verdict:|*wrong*.","red"],["Keep|*your muscle*.","grn"],None],
 [["METABOLISM","age","red"],["CLAIM","slows at 40","red"],["DATA","n = 6,421","ice"],["METHOD","labeled water","ice"],["20-60 Y","stable","grn"],["CAVEAT","size-adjusted","amb"],["VERDICT","wrong","red"],["TRY IT","keep muscle","grn"],None],
 [["ILLUSTRATION",""],None,["PONTZER ET AL. 2021","SCIENCE"],None,["DAILY ENERGY EXPENDITURE","ADJUSTED FOR BODY SIZE"],["ADJUSTED FOR SIZE",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(mito='mito',fiber='fiber'),C(dl='deadlift'),
 [img('mito',0,2,[('Slows at 40?','red',0)]),
  paper(2,4,'SCIENCE · 2021','Daily energy expenditure through the human life course','PONTZER ET AL.',{'to':6421,'sub':['PEOPLE · 29 COUNTRIES'],'size':200}),
  cards(4,6,[('AGE 20-60','Stable','grn','✓',4),('AGE 60+','Slow decline','amb','!',4)]),
  comp(6,7,('fiber','AT 40','grn'),('mito','AT 60+','amb'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('dl',7,8,[('Keep your muscle','grn',7)],.7),
  end(8,'MYTH CHECK',[["Not",'ink'],["*your* metabolism.",'grn'],["Send this.",'ink']],'Send this.','PONTZER ET AL. 2021 · '+NMA,tagcol='red')],
 "Does metabolism slow down at 40? In 6,421 people aged 8 days to 95 years, size-adjusted daily energy expenditure stayed stable from 20 to 60 and declined only after 60.\nDo you blame your metabolism?\nSource: Pontzer et al., Science 2021 (doubly labeled water, n = 6,421, 29 countries). Adjusted for body size - losing muscle or moving less still lowers calorie burn.\nSend this to someone who blames their metabolism.\n#osteoathletic #metabolism #weightloss #mythbusting #over40",tagcol='red')

# 700 Jensen resting heart rate (MYSTERY)
V('OA-700','mystery')
mk('OA-700','HEART_restinghr','HEART  #18','Your resting pulse|*tells a story*.','amb','JENSEN ET AL. 2013 · HEART',
 ["Your resting pulse may say more than you think. It's free to measure.","Most people never check it. And the risk showed up even in fit men.","Danish researchers followed two thousand seven hundred ninety-eight healthy, employed men for sixteen years.","They measured resting heart rate and fitness, and adjusted for activity, smoking and blood pressure.","A resting pulse over ninety was linked to about three times the risk of death, compared with fifty or less.","It's observational, men only. And fitness was measured years before the pulse.","One possible reason: a high resting pulse can signal strain on the heart and nervous system.","Check your pulse tomorrow morning, before you get up. If it's often above ninety, see your doctor.","Send this to someone who has never checked their pulse."],
 [["Your resting pulse|*tells a story*.","amb"],["Even in|*fit* men.","amb"],["*2,798* men,|*16* years.","ice"],["Adjusted for|*fitness*.","ice"],["Over 90 bpm:|*×3* risk.","red"],["*Observational*.|Men only.","amb"],["One possible|*reason*.","amb"],["Check it|*tomorrow*.","grn"],None],
 [["PULSE","resting","amb"],None,["COHORT","n = 2,798","ice"],["ADJUSTED","fitness","ice"],["> 90 BPM","HR 3.06","red"],["TYPE","association","amb"],None,["TRY IT","morning pulse","grn"],None],
 [["ILLUSTRATION",""],None,["JENSEN ET AL. 2013","HEART · COPENHAGEN MALE STUDY"],None,["VS PULSE 50 OR LESS","RELATIVE"],["OBSERVATIONAL","MEN ONLY"],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 IM(heart='heart',brain='brain'),C(run='run'),
 [img('heart',0,2,[('Free to measure','amb',0)]),
  paper(2,4,'HEART · 2013','Elevated resting heart rate, physical fitness and all-cause mortality: a 16-year follow-up in the Copenhagen Male Study','JENSEN ET AL.',{'to':2798,'sub':['HEALTHY MEN · 16 YEARS'],'size':200}),
  bars(4,6,'RISK OF DEATH · RELATIVE',[row('50 BPM OR LESS',1,'grn',4,'×1'),row('OVER 90 BPM',3.06,'red',4,'×#',2)],3.5,'JENSEN ET AL. 2013'),
  img('brain',6,7,[('One possible reason','amb',6)]),clip('run',7,8,[('Check it tomorrow','grn',7)],.8),
  end(8,'HEART',[["Know",'ink'],["your *resting pulse*.",'grn'],["Send this.",'ink']],'Send this.','JENSEN ET AL. 2013 · ASSOCIATION',tagcol='amb')],
 "Resting heart rate and longevity: in 2,798 healthy men followed for 16 years, a resting pulse over 90 was linked to about 3 times the risk of death vs 50 or less, even after adjusting for fitness.\nWhat's your resting heart rate?\nSource: Jensen et al., Heart 2013 (Copenhagen Male Study, n = 2,798). Association, not causation; men only.\nSend this to someone who has never checked their pulse.\n#osteoathletic #hearthealth #heartrate #longevity #over40",tagcol='amb')

# 701 Liu & Latham PRT (SCENE)
V('OA-701','scene')
mk('OA-701','MUSCLE_prt','MUSCLE  #20','Two pushes to|*get up*?','grn','LIU & LATHAM 2009 · COCHRANE',
 ["Getting out of a chair takes two pushes now. And the stairs feel steeper.","Most people call that age. But it may be weakness you can still change.","A Cochrane review pooled one hundred twenty-one trials with six thousand seven hundred older adults.","They tested progressive strength training, two to three times a week, against no training.","Older adults got stronger. And everyday tasks like rising from a chair and climbing stairs got easier.","The gains in daily function were small but real. Joint pain and soreness were common side effects.","But the gains came with simple equipment. Therefore, it's never too late to start.","Start with sit-to-stands from a chair. Three sets, twice a week, add weight slowly.","Send this to a parent who struggles with stairs."],
 [["Two pushes to|*get up*?","grn"],["Age, or|*weakness*?","amb"],["*121* trials,|*6,700* adults.","ice"],["Strength training|*2-3× a week*.","ice"],["Chairs and stairs:|*easier*.","grn"],["Small but|*real*.","amb"],["Never too late|to *start*.","grn"],["Sit-to-stands,|*2× a week*.","grn"],None],
 [["STRENGTH","older adults","grn"],None,["COCHRANE","121 RCTs","ice"],["DOSE","2-3×/week","ice"],["FUNCTION","improved","grn"],["EFFECT","small","amb"],None,["TRY IT","sit-to-stand","grn"],None],
 [["ILLUSTRATION",""],None,["LIU & LATHAM 2009","COCHRANE REVIEW"],None,["STRENGTH + FUNCTION",""],["SMALL EFFECT ON FUNCTION",""],None,["OUR TAKEAWAY",NMA]],
 IM(thigh='thigh_xs',fiber='fiber'),C(sit='sitstand'),
 [clip('sit',0,2,[('Two pushes now','amb',0)],.8),
  paper(2,4,'COCHRANE REVIEW · 2009','Progressive resistance strength training for improving physical function in older adults','LIU & LATHAM',{'to':121,'sub':['TRIALS · 6,700 OLDER ADULTS'],'size':240}),
  cards(4,6,[('STRENGTH','Clearly better','grn','✓',4),('CHAIR + STAIRS','Easier','grn','✓',4),('WALKING SPEED','Smaller gain','amb','~',4)]),
  img('fiber',6,7,[('Never too late','grn',6)]),clip('sit',7,8,[('Sit-to-stands, 2x a week','grn',7)],.8),
  end(8,'MUSCLE',[["Stronger",'ink'],["*at any age*.",'grn'],["Send this.",'ink']],'Send this.','LIU & LATHAM 2009 · '+NMA)],
 "Strength training for older adults: a Cochrane review of 121 trials (n = 6,700) found progressive strength training made older adults stronger and made rising from a chair and climbing stairs easier.\nCan you stand up from a chair without your hands?\nSource: Liu & Latham, Cochrane 2009 (121 RCTs, n = 6,700). Small gains in daily function; joint pain and soreness were reported.\nSend this to a parent who struggles with stairs.\n#osteoathletic #strengthtraining #healthyaging #sarcopenia #over60",tagcol='grn')

# 702 Bisset tennis elbow (VERSUS)
V('OA-702','versus')
mk('OA-702','ELBOW_bisset','ELBOW  #2','Tennis elbow:|*shot, physio or wait*?','ice','BISSET ET AL. 2006 · BMJ',
 ["Tennis elbow. A cortisone shot, physio, or just wait it out?","The shot sounds fastest. Pick your option.","Australian researchers randomized one hundred ninety-eight adults with tennis elbow, average age forty-eight.","Eight sessions of physio with exercise, a steroid injection, or wait and see.","At six weeks, the shot won. But at one year, it lost. Many who improved relapsed, and the shot group did worse than physio.","Physio and waiting ended up similar at one year. Physio just got there faster.","Therefore, the fastest fix isn't the best long-term choice.","Sore elbow? Try physio with gradual grip and wrist exercises before a shot.","Send this to someone with a sore elbow."],
 [["Tennis elbow:|*shot, physio or wait*?","ice"],["Pick your|*option*.","amb"],["*198* adults,|avg *48*.","ice"],["Shot, physio,|or *wait*.","ice"],["6 weeks: *shot*.|1 year: *physio*.","grn"],["Physio ≈ wait|at *1 year*.","amb"],["Fast isn't|*best*.","grn"],["Grip exercises|*first*.","grn"],None],
 [["ELBOW","tennis","ice"],["QUIZ","pick","amb"],["RCT","n = 198","ice"],["ARMS","3","ice"],["1 YEAR","shot worst","grn"],["RELAPSE","47 of 65","amb"],None,["TRY IT","physio","grn"],None],
 [["ILLUSTRATION",""],None,["BISSET ET AL. 2006","BMJ · RCT"],None,["SUCCESS AT 6 WEEKS · LONG-TERM",""],["AGE 18-65",""],None,["OUR TAKEAWAY",NMA]],
 IM(hand='hand',shoulder='shoulder'),{},
 [img('hand',0,2,[('Shot, physio, or wait?','ice',0)]),
  paper(2,4,'BMJ · 2006','Mobilisation with movement and exercise, corticosteroid injection, or wait and see for tennis elbow','BISSET ET AL.',{'to':198,'sub':['ADULTS · AVG AGE 48'],'size':220}),
  bars(4,6,'SUCCESS AT 6 WEEKS',[row('WAIT AND SEE',27,'amb',4,'# %'),row('PHYSIO',65,'ice',4,'# %'),row('SHOT',78,'grn',4,'# %')],90,'BISSET ET AL. 2006'),
  img('hand',6,7,[("Fast isn't best",'amb',6)]),img('shoulder',7,8,[('Grip exercises first','grn',7)]),
  end(8,'ELBOW',[["Fast",'ink'],["*isn't* best.",'grn'],["Send this.",'ink']],'Send this.','BISSET ET AL. 2006 · '+NMA)],
 "Tennis elbow: a cortisone shot worked best at 6 weeks, but many relapsed and by 1 year the injection group did worse than physiotherapy.\nHave you had tennis elbow?\nSource: Bisset et al., BMJ 2006 (RCT, n = 198, age 18-65). Physio and wait-and-see were similar at 1 year. Talk to your doctor.\nSend this to someone with a sore elbow.\n#osteoathletic #tenniselbow #elbowpain #physio #over40")

# 703 Liu Y resistance exercise CVD (MYTH)
V('OA-703','myth')
mk('OA-703','MC41_liftlittle','MYTH CHECK  #41','Hours of lifting|for your *heart*?','red','LIU ET AL. 2019 · MED SCI SPORTS EXERC',
 ["You need hours in the gym to protect your heart. Otherwise, why bother?","That belief keeps busy people away from weights. But the data says the bar is low.","Researchers followed twelve thousand five hundred ninety-one adults, average age forty-seven, for about ten years.","They tracked weekly weight training, separate from cardio.","Lifting one to fifty-nine minutes a week was linked to forty to seventy percent fewer heart attacks and strokes.","It's observational. And more than an hour a week didn't show extra benefit in this data.","Therefore the myth, only long gym sessions count? Wrong.","Two short strength sessions a week are enough to start. Even twenty minutes each.","Send this to someone who says they don't have time to lift."],
 [["Hours of lifting|for your *heart*?","red"],["The bar is|*low*.","amb"],["*12,591* adults,|avg *47*.","ice"],["Weights,|*apart from cardio*.","ice"],["Under 1 hour/week:|*-40 to -70 %*.","grn"],["*Observational*.","amb"],["Verdict:|*wrong*.","red"],["*2* short|sessions.","grn"],None],
 [["WEIGHTS","heart","red"],["CLAIM","hours needed","red"],["COHORT","n = 12,591","ice"],["FOCUS","resistance","ice"],["CVD EVENTS","-40 to -70 %","grn"],["TYPE","association","amb"],["VERDICT","wrong","red"],["TRY IT","2× 20 min","grn"],None],
 [["ILLUSTRATION",""],None,["LIU ET AL. 2019","MED SCI SPORTS EXERC"],None,["CVD EVENTS · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(heart='heart',fiber='fiber'),C(dl='deadlift'),
 [clip('dl',0,2,[('Hours in the gym?','red',0)],.7),
  paper(2,4,'MED SCI SPORTS EXERC · 2019','Associations of resistance exercise with cardiovascular disease morbidity and mortality','LIU ET AL.',{'to':12591,'sub':['ADULTS · AVG AGE 47'],'size':180}),
  ring(4,6,.55,'40-70 %',['FEWER HEART EVENTS','UNDER 1 HOUR/WEEK'],'grn'),
  comp(6,7,('fiber','1 HOUR+','ice'),('heart','UNDER 1 HOUR','grn'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('dl',7,8,[('2 short sessions','grn',7)],.7),
  end(8,'MYTH CHECK',[["Short",'ink'],["*still* counts.",'grn'],["Send this.",'ink']],'Send this.','LIU ET AL. 2019 · ASSOCIATION',tagcol='red')],
 "How much weight training protects your heart? In 12,591 adults, lifting just 1-59 minutes a week was linked to 40-70% fewer heart attacks and strokes, independent of cardio.\nHow many minutes do you lift each week?\nSource: Liu et al., Med Sci Sports Exerc 2019 (Aerobics Center Longitudinal Study, n = 12,591, mean age 47). Association, not causation.\nSend this to someone who says they don't have time to lift.\n#osteoathletic #strengthtraining #hearthealth #mythbusting #over40",tagcol='red')

# 704 Livingston dementia (MYSTERY)
V('OA-704','mystery')
mk('OA-704','BRAIN_lancet12','BRAIN  #12','Dementia:|*not just fate*.','grn','LIVINGSTON ET AL. 2020 · LANCET',
 ["Dementia feels like fate. Mostly genes and bad luck.","But one expert report found a big share in our hands. And the top factor surprised people.","Twenty-eight experts reviewed the evidence for the Lancet Commission on dementia.","They estimated how much dementia twelve risk factors account for, across the whole life.","Together, the twelve factors account for about forty percent of dementia. The biggest single one: hearing loss in midlife.","This is a model, not measured. And it's about populations, not your personal risk.","But many factors are things we can change: blood pressure, smoking, inactivity, isolation.","Pick one today. Check your blood pressure, or book a hearing test.","Send this to someone who thinks dementia is just bad luck."],
 [["Dementia:|*not just fate*.","grn"],["The top factor|*surprised*.","amb"],["*28* experts.","ice"],["*12* risk|factors.","ice"],["About *40 %*.|Top: *hearing*.","grn"],["*Model*,|not measured.","amb"],["Many are|*changeable*.","grn"],["Pick *one*|today.","grn"],None],
 [["DEMENTIA","risk factors","grn"],None,["REPORT","Lancet","ice"],["FACTORS","12","ice"],["SHARE","~40 %","grn"],["TYPE","model","amb"],None,["TRY IT","pick one","grn"],None],
 [["ILLUSTRATION",""],None,["LIVINGSTON ET AL. 2020","LANCET COMMISSION"],None,["POPULATION ESTIMATE",""],["MODEL, NOT MEASURED",""],None,["OUR TAKEAWAY",NMA]],
 IM(brain='brain',heart='heart'),WALK,
 [img('brain',0,2,[('Genes and bad luck?','amb',0)]),
  paper(2,4,'LANCET · 2020','Dementia prevention, intervention, and care: 2020 report of the Lancet Commission','LIVINGSTON ET AL.',{'to':12,'sub':['MODIFIABLE RISK FACTORS'],'size':260}),
  bars(4,6,'SHARE OF DEMENTIA',[row('HEARING LOSS',8,'grn',4,'# %'),row('LESS EDUCATION',7,'ice',4,'# %'),row('SMOKING',5,'ice',4,'# %')],10,'LIVINGSTON ET AL. 2020 · MODEL'),
  img('heart',6,7,[('Many are changeable','grn',6)]),clip('walk',7,8,[('Pick one today','grn',7)],.9),
  end(8,'BRAIN',[["Not",'ink'],["*just* fate.",'grn'],["Send this.",'ink']],'Send this.','LIVINGSTON ET AL. 2020 · MODEL, NOT MEASURED')],
 "Can dementia be prevented? The 2020 Lancet Commission estimated that 12 modifiable risk factors account for about 40% of dementia worldwide; midlife hearing loss was the largest single factor.\nWhich factor would you tackle first?\nSource: Livingston et al., Lancet 2020 (Lancet Commission, 28 experts). Model, not measured - population estimates, not individual risk.\nSend this to someone who thinks dementia is just bad luck.\n#osteoathletic #dementia #brainhealth #hearingloss #over50",tagcol='grn')

# 705 Lee DC running 5-10 min (SCENE)
V('OA-705','scene')
mk('OA-705','HEART_run5min','HEART  #19','Five minutes|of running.','grn','LEE ET AL. 2014 · JACC',
 ["Five minutes of running. Is that even worth lacing up?","You skip it because it feels too short to matter. But short runs showed up in the data.","Researchers followed fifty-five thousand one hundred thirty-seven adults, average age forty-four, for fifteen years.","They compared runners with non-runners, and looked at how much and how fast they ran.","Runners had a thirty percent lower risk of death, and lived about three years longer. Even five to ten minutes a day, at slow speeds.","It's observational. Runners may differ in other healthy ways.","But the benefit barely grew with more running. Therefore, short and slow counts.","Lace up tomorrow. Five to ten minutes of easy jogging, or brisk walking if your joints say no.","Send this to someone who thinks a short run isn't worth it."],
 [["Five minutes|of running.","grn"],["Too short|to *matter*?","amb"],["*55,137* adults,|*15* years.","ice"],["Runners vs|*non-runners*.","ice"],["*-30 %* risk.|*+3* years.","grn"],["*Observational*.","amb"],["Short and slow|*counts*.","grn"],["*5-10 min*,|easy.","grn"],None],
 [["RUNNING","dose","grn"],None,["COHORT","n = 55,137","ice"],["FOLLOW-UP","15 years","ice"],["DEATH","-30 %","grn"],["TYPE","association","amb"],None,["TRY IT","5-10 min","grn"],None],
 [["ILLUSTRATION",""],None,["LEE ET AL. 2014","J AM COLL CARDIOL"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart'),C(run='run'),
 [clip('run',0,2,[('Worth it?','amb',0)],.8),
  paper(2,4,'J AM COLL CARDIOL · 2014','Leisure-time running reduces all-cause and cardiovascular mortality risk','LEE ET AL.',{'to':55137,'sub':['ADULTS · AVG AGE 44'],'size':180}),
  bars(4,6,'LOWER RISK VS NON-RUNNERS',[row('ALL-CAUSE DEATH',30,'grn',4,'-# %'),row('HEART DEATH',45,'grn',4,'-# %')],55,'LEE ET AL. 2014 · RELATIVE'),
  img('heart',6,7,[('Short and slow counts','grn',6)]),clip('run',7,8,[('5-10 min, easy','grn',7)],.8),
  end(8,'HEART',[["Short",'ink'],["*counts*.",'grn'],["Send this.",'ink']],'Send this.','LEE ET AL. 2014 · ASSOCIATION')],
 "How much running do you need? In 55,137 adults followed for 15 years, runners had 30% lower risk of death and lived about 3 years longer, even running just 5-10 minutes a day at slow speeds.\nHow many minutes do you run?\nSource: Lee et al., JACC 2014 (Aerobics Center Longitudinal Study, n = 55,137, mean age 44). Association, not causation.\nSend this to someone who thinks a short run isn't worth it.\n#osteoathletic #running #hearthealth #longevity #over40",tagcol='grn')

# 706 Kise meniscus (VERSUS)
V('OA-706','versus')
mk('OA-706','KNEE_meniscus','KNEE  #13','Torn meniscus:|*surgery or training*?','ice','KISE ET AL. 2016 · BMJ',
 ["Torn meniscus on your MRI. Surgery, or a strength program?","A tear sounds like something to fix. Make your choice.","Norwegian researchers randomized one hundred forty adults, average age fifty, with a worn-down meniscus tear.","Half had keyhole surgery. Half did twelve weeks of supervised exercise, two to three times a week.","After two years, knee function was the same. And the exercise group got stronger thighs.","Most had no arthritis on X-ray. Nineteen percent of the exercise group later had surgery, with no extra benefit.","Therefore, for a worn tear without locking, training deserves the first try.","Degenerative tear? Ask about twelve weeks of supervised strength training first.","Send this to someone whose MRI showed a meniscus tear."],
 [["Torn meniscus:|*surgery or training*?","ice"],["A tear sounds|*fixable*.","amb"],["*140* adults,|avg *50*.","ice"],["Surgery vs|*12 weeks training*.","ice"],["2 years:|*same function*.","grn"],["*19 %* later|had surgery.","amb"],["Training|*first*.","grn"],["*12 weeks*,|supervised.","grn"],None],
 [["MENISCUS","degenerative","ice"],["QUIZ","choose","amb"],["RCT","n = 140","ice"],["ARMS","2","ice"],["KOOS4","no difference","grn"],["CROSSOVER","19 %","amb"],None,["TRY IT","12 weeks","grn"],None],
 [["ILLUSTRATION",""],None,["KISE ET AL. 2016","BMJ · RCT"],None,["KOOS4 · 2 YEARS",""],["NO X-RAY ARTHRITIS IN 96 %",""],None,["OUR TAKEAWAY",NMA]],
 IM(knee='knee_acl',thigh='thigh_xs'),C(sq='squat'),
 [comp(0,2,('knee','SURGERY','ice'),('thigh','TRAINING','ice')),
  paper(2,4,'BMJ · 2016','Exercise therapy versus arthroscopic partial meniscectomy for degenerative meniscal tear in middle aged patients','KISE ET AL.',{'to':140,'sub':['ADULTS · AVG AGE 50'],'size':220}),
  cards(4,6,[('KNEE FUNCTION','Same at 2 years','grn','✓',4),('THIGH STRENGTH','Better with training','grn','✓',4)]),
  img('thigh',6,7,[('Training first','grn',6)]),clip('sq',7,8,[('12 weeks, supervised','grn',7)],.6),
  end(8,'KNEE',[["Train",'ink'],["*before* you cut.",'grn'],["Send this.",'ink']],'Send this.','KISE ET AL. 2016 · '+NMA)],
 "Degenerative meniscus tear: in 140 middle-aged adults, 12 weeks of supervised exercise matched keyhole surgery for knee function at 2 years, and built stronger thighs.\nHas an MRI shown a meniscus tear for you?\nSource: Kise et al., BMJ 2016 (RCT, n = 140, mean age 50). 96% had no X-ray arthritis; 19% of the exercise group later had surgery. Talk to your doctor.\nSend this to someone whose MRI showed a meniscus tear.\n#osteoathletic #meniscus #kneepain #kneesurgery #over40")

# 707 Wen 15 min/day (MYTH)
V('OA-707','myth')
mk('OA-707','MC42_15min','MYTH CHECK  #42',"30 minutes,|or *don't bother*?",'red','WEN ET AL. 2011 · LANCET',
 ["Thirty minutes a day, or don't bother. That's the rule, right?","Many people skip exercise completely because they can't hit thirty. But half that showed up in the data.","Researchers in Taiwan followed four hundred sixteen thousand one hundred seventy-five adults for about eight years.","They compared inactive people with people doing different amounts of exercise.","Just fifteen minutes a day was linked to fourteen percent lower risk of death, and about three extra years of life.","It's observational and self-reported. More exercise gave more benefit, about four percent per extra fifteen minutes.","Therefore the myth, under thirty minutes is useless? Wrong.","No time today? Take a brisk fifteen-minute walk. Then build from there.","Send this to someone who says they don't have thirty minutes."],
 [["30 minutes,|or *don't bother*?","red"],["Half that|*showed up*.","amb"],["*416,175*|adults.","ice"],["Inactive vs|*active*.","ice"],["15 min/day:|*-14 %*, *+3 y*.","grn"],["Each extra 15 min:|*-4 %*.","amb"],["Verdict:|*wrong*.","red"],["*15 minutes*|today.","grn"],None],
 [["EXERCISE","minimum","red"],["CLAIM","30 min or nothing","red"],["COHORT","n = 416,175","ice"],["FOLLOW-UP","~8 years","ice"],["15 MIN/DAY","-14 %","grn"],["TYPE","association","amb"],["VERDICT","wrong","red"],["TRY IT","15 min walk","grn"],None],
 [["ILLUSTRATION",""],None,["WEN ET AL. 2011","LANCET · TAIWAN"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","SELF-REPORTED"],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),WALK,
 [clip('walk',0,2,[('30 or nothing?','red',0)],.9),
  paper(2,4,'LANCET · 2011','Minimum amount of physical activity for reduced mortality and extended life expectancy','WEN ET AL.',{'to':416175,'sub':['ADULTS · TAIWAN'],'size':170}),
  ring(4,6,.14,'-14 %',['RISK OF DEATH','15 MINUTES A DAY'],'grn'),
  comp(6,7,('mito','0 MIN','amb'),('heart','15 MIN','grn'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('walk',7,8,[('15 minutes today','grn',7)],.9),
  end(8,'MYTH CHECK',[["15",'ink'],["*beats* zero.",'grn'],["Send this.",'ink']],'Send this.','WEN ET AL. 2011 · ASSOCIATION',tagcol='red')],
 "Is 15 minutes of exercise enough? In 416,175 adults, 15 minutes a day was linked to 14% lower risk of death and about 3 extra years of life expectancy vs being inactive.\nWhat can you fit into 15 minutes?\nSource: Wen et al., Lancet 2011 (cohort, n = 416,175, Taiwan, ~8 years). Association, not causation; self-reported activity.\nSend this to someone who says they don't have thirty minutes.\n#osteoathletic #longevity #walking #mythbusting #over40",tagcol='red')

# 708 Sabia sleep dementia (MYSTERY)
V('OA-708','mystery')
mk('OA-708','SLEEP_dementia','SLEEP  #3','Short sleep at 50,|*brain at 75*?','amb','SABIA ET AL. 2021 · NAT COMMUN',
 ["Six hours of sleep at fifty. Plenty, you think. Your brain may disagree decades later.","Most dementia shows up after seventy. So why look at sleep at fifty?","British researchers followed seven thousand nine hundred fifty-nine adults for about twenty-five years.","They recorded sleep at ages fifty, sixty, and seventy, and tracked who developed dementia.","People who consistently slept six hours or less had about thirty percent higher dementia risk than seven-hour sleepers.","It's observational and sleep was self-reported. Early brain changes might also cut sleep.","But the link appeared more than twenty-five years before diagnosis.","Protect seven hours. Fixed bedtime, dark room, no screens in the last half hour.","Send this to someone who brags about sleeping five hours."],
 [["Short sleep at 50,|*brain at 75*?","amb"],["Why look|at *fifty*?","amb"],["*7,959* adults,|*25* years.","ice"],["Sleep at|*50, 60, 70*.","ice"],["6 h or less:|*+30 %*.","red"],["*Observational*.","amb"],["*25 years*|before diagnosis.","amb"],["Protect|*7 hours*.","grn"],None],
 [["SLEEP","dementia","amb"],None,["COHORT","n = 7,959","ice"],["AGES","50 · 60 · 70","ice"],["SHORT SLEEP","+30 %","red"],["TYPE","association","amb"],None,["TRY IT","7 hours","grn"],None],
 [["ILLUSTRATION",""],None,["SABIA ET AL. 2021","NAT COMMUN · WHITEHALL II"],None,["VS 7 HOURS · RELATIVE",""],["OBSERVATIONAL","SELF-REPORTED"],None,["OUR TAKEAWAY",NMA]],
 IM(brain='brain'),WALK,
 [img('brain',0,2,[('6 hours is plenty?','amb',0)]),
  paper(2,4,'NATURE COMMUNICATIONS · 2021','Association of sleep duration in middle and old age with incidence of dementia','SABIA ET AL.',{'to':7959,'sub':['ADULTS · 25 YEARS'],'size':200}),
  bars(4,6,'DEMENTIA RISK VS 7 HOURS',[row('7 HOURS',1,'grn',4,'×1'),row('6 HOURS OR LESS',1.3,'red',4,'+30 %')],1.5,'SABIA ET AL. 2021 · PERSISTENT SHORT SLEEP'),
  img('brain',6,7,[('25 years before diagnosis','amb',6)]),clip('walk',7,8,[('Protect 7 hours','grn',7)],.9),
  end(8,'SLEEP',[["Protect",'ink'],["*7 hours*.",'grn'],["Send this.",'ink']],'Send this.','SABIA ET AL. 2021 · ASSOCIATION',tagcol='amb')],
 "Sleep and dementia: in 7,959 adults followed for 25 years, consistently sleeping 6 hours or less at ages 50-70 was linked to about 30% higher dementia risk vs 7 hours.\nHow many hours do you sleep?\nSource: Sabia et al., Nature Communications 2021 (Whitehall II, n = 7,959). Association, not causation; self-reported sleep.\nSend this to someone who brags about sleeping five hours.\n#osteoathletic #sleep #dementia #brainhealth #over50",tagcol='amb')

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'specs_h2.py')).read())

if __name__=='__main__':
    import sys,random,collections
    only=sys.argv[1:]
    ids=sorted(S);random.seed(6940);vv=['fraser']*20+['arthur']*10;random.shuffle(vv);VM=dict(zip(ids,vv))
    print(len(ids),collections.Counter(SH.values()))
    f1=[S[k]['say'][0].split()[0].lower() for k in ids];print('dup first words',[w for w,c in collections.Counter(f1).items() if c>1])
    for k,v in S.items():
        if only and k not in only: continue
        d=os.path.join(OUT,k);os.makedirs(d,exist_ok=True);vf=os.path.join(d,'voice_choice.txt')
        if os.path.exists(vf): v['voice']=open(vf).read().strip()
        else: v['voice']=VM[k];open(vf,'w').write(v['voice'])
        v['id']=k;v['shape']=SH.get(k)
        json.dump(v,open(os.path.join(d,'spec.json'),'w'),indent=1,ensure_ascii=False);print(k,v['voice'],len(' '.join(v['say'])))
