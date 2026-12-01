# 709 El-Khoury fall injuries (SCENE)
V('OA-709','scene')
mk('OA-709','FALLS_injuries','FALLS  #4',"Falls happen.|*Fractures don't have to*.",'grn','EL-KHOURY ET AL. 2013 · BMJ',
 ["Falls happen. Broken bones don't have to.","She tripped on the rug last winter. It was the fracture that changed everything, not the fall.","French researchers pooled seventeen trials with four thousand three hundred five adults over sixty, average age seventy-six.","They asked whether fall-prevention exercise also prevents the injuries from falls.","Exercise cut injurious falls by thirty-seven percent, and falls ending in a fracture by sixty-one percent.","The programs varied a lot, and most participants were women.","But most included balance, gait and strength work. Therefore, the type of training matters.","Train balance and leg strength three times a week. Walking alone isn't enough.","Send this to someone who's had a fall this year."],
 [["Falls happen.|*Fractures don't have to*.","grn"],["The fracture changed|*everything*.","amb"],["*17* trials,|*4,305* adults.","ice"],["Fewer *injuries*|too?","ice"],["Fractures:|*-61 %*.","grn"],["Programs|*varied*.","amb"],["Balance, gait,|*strength*.","grn"],["*3× a week*.","grn"],None],
 [["FALLS","injuries","grn"],None,["META","17 RCTs","ice"],["AGE","avg 76","ice"],["FRACTURES","-61 %","grn"],["MIX","77 % women","amb"],None,["TRY IT","3× week","grn"],None],
 [["ILLUSTRATION",""],None,["EL-KHOURY ET AL. 2013","BMJ · META-ANALYSIS"],None,["RATE RATIOS · RELATIVE",""],["HETEROGENEOUS PROGRAMS",""],None,["OUR TAKEAWAY",NMA]],
 IM(hip='hip',osteo='bone_osteo',ankle='ankle'),C(step='stepup'),
 [img('hip',0,2,[('The fracture, not the fall','amb',0)]),
  paper(2,4,'BMJ · 2013','The effect of fall prevention exercise programmes on fall induced injuries in community dwelling older adults','EL-KHOURY ET AL.',{'to':4305,'sub':['ADULTS 60+ · 17 TRIALS'],'size':200}),
  bars(4,6,'FEWER WITH EXERCISE',[row('INJURIOUS FALLS',37,'ice',4,'-# %'),row('SEVERE INJURIES',43,'ice',4,'-# %'),row('FRACTURES',61,'grn',4,'-# %')],70,'EL-KHOURY ET AL. 2013 · RELATIVE'),
  img('ankle',6,7,[('Balance, gait, strength','grn',6)]),clip('step',7,8,[('3x a week','grn',7)],.8),
  end(8,'FALLS',[["Train",'ink'],["*to fall safer*.",'grn'],["Send this.",'ink']],'Send this.','EL-KHOURY ET AL. 2013 · '+NMA)],
 "Can exercise prevent fractures from falls? A meta-analysis of 17 trials (n = 4,305, mean age 76) found fall-prevention exercise cut injurious falls by 37% and fall-related fractures by 61%.\nHave you had a fall in the last year?\nSource: El-Khoury et al., BMJ 2013 (meta-analysis, 17 RCTs). Programs varied; 77% women.\nSend this to someone who's had a fall this year.\n#osteoathletic #falls #fracture #balance #over65",tagcol='grn')

# 710 Willis STRRIDE (VERSUS)
V('OA-710','versus')
mk('OA-710','METAB_cardioweights','METABOLISM  #9','Fat loss:|*cardio or weights*?','ice','WILLIS ET AL. 2012 · J APPL PHYSIOL',
 ["Trying to lose fat? Cardio, weights, or both?","Weights are the trend right now. Pick your side.","US researchers randomized overweight, sedentary adults aged eighteen to seventy. One hundred nineteen finished.","Eight months of supervised cardio, weight training, or both.","For fat loss, cardio won. Cardio and the combination cut more fat than weights alone. But only weights built lean mass.","Weight training alone barely moved the scale. And this was one group of overweight adults.","So each tool does a different job. Therefore, combine them.","Losing fat? Walk or cycle most days, and lift twice a week to keep your muscle.","Send this to someone who only does one or the other."],
 [["Fat loss:|*cardio or weights*?","ice"],["Pick your|*side*.","amb"],["*119* adults,|18-70.","ice"],["*8 months*,|3 groups.","ice"],["Fat: *cardio*.|Muscle: *weights*.","grn"],["One group of|*overweight* adults.","amb"],["Different|*jobs*.","grn"],["Cardio *+*|lifting.","grn"],None],
 [["FAT LOSS","mode","ice"],["QUIZ","pick","amb"],["RCT","n = 119","ice"],["DURATION","8 months","ice"],["FAT","cardio best","grn"],["LEAN MASS","weights","amb"],None,["TRY IT","combine","grn"],None],
 [["ILLUSTRATION",""],None,["WILLIS ET AL. 2012","J APPL PHYSIOL · STRRIDE"],None,["FAT MASS + LEAN MASS",""],["OVERWEIGHT ADULTS",""],None,["OUR TAKEAWAY",NMA]],
 IM(mito='mito',fiber='fiber'),C(run='run',dl='deadlift'),
 [comp(0,2,('mito','CARDIO','ice'),('fiber','WEIGHTS','ice')),
  paper(2,4,'J APPL PHYSIOL · 2012','Effects of aerobic and/or resistance training on body mass and fat mass in overweight or obese adults','WILLIS ET AL.',{'to':119,'sub':['ADULTS · 8 MONTHS'],'size':240}),
  cards(4,6,[('CARDIO','Most fat lost','grn','✓',4),('CARDIO + WEIGHTS','Fat lost + muscle','grn','✓',4),('WEIGHTS ONLY','Muscle gained','ice','~',4)]),
  img('fiber',6,7,[('Different jobs','grn',6)]),clip('dl',7,8,[('Lift twice a week','grn',7)],.7),
  end(8,'METABOLISM',[["Use",'ink'],["*both*.",'grn'],["Send this.",'ink']],'Send this.','WILLIS ET AL. 2012 · '+NMA)],
 "Cardio or weights for fat loss? In an 8-month trial of overweight adults, cardio (alone or combined) cut more fat than weights alone, while weights were needed to build lean mass.\nWhich do you do more of?\nSource: Willis et al., J Appl Physiol 2012 (STRRIDE AT/RT RCT, n = 119 completers, age 18-70).\nSend this to someone who only does one or the other.\n#osteoathletic #fatloss #cardio #strengthtraining #over40")

# 711 Hall ultra-processed (MYTH)
V('OA-711','myth')
mk('OA-711','MC43_upf','MYTH CHECK  #43','A calorie|is a *calorie*?','amb','HALL ET AL. 2019 · CELL METAB',
 ["A calorie is a calorie. Where it comes from doesn't matter.","It sounds like simple math. But the plate changed how much people ate.","At the US National Institutes of Health, twenty adults lived in a research unit for four weeks.","Two weeks of ultra-processed meals, two weeks of unprocessed meals. Matched for calories, sugar, fat and fiber. Eat as much as you like.","On ultra-processed food, they ate about five hundred more calories a day, and gained about two pounds.","Small study, young adults, only two weeks each. Calories still counted for weight.","Verdict: half true. Calories count, but processed food made people eat more of them.","Build meals from foods your grandparents would recognize. Start with breakfast.","Send this to someone who counts calories but eats out of packets."],
 [["A calorie|is a *calorie*?","amb"],["The plate changed|*intake*.","amb"],["*20* adults,|*4 weeks*.","ice"],["Matched menus.|*Eat freely*.","ice"],["*+500 kcal*/day.|*+2 lb*.","red"],["*Small* study.","amb"],["Verdict:|*half true*.","amb"],["Real food,|*start at breakfast*.","grn"],None],
 [["CALORIES","food type","amb"],["CLAIM","all equal","amb"],["RCT","n = 20","ice"],["DESIGN","crossover","ice"],["INTAKE","+508 kcal/day","red"],["EVIDENCE","small","amb"],["VERDICT","half true","amb"],["TRY IT","real food","grn"],None],
 [["ILLUSTRATION",""],None,["HALL ET AL. 2019","CELL METABOLISM · NIH"],None,["ENERGY INTAKE · 2 WEEKS",""],["SMALL STUDY",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(mito='mito',brain='brain'),WALK,
 [img('mito',0,2,[('Just math?','amb',0)]),
  paper(2,4,'CELL METABOLISM · 2019','Ultra-processed diets cause excess calorie intake and weight gain: an inpatient randomized controlled trial','HALL ET AL.',{'to':20,'sub':['ADULTS · NIH CLINICAL CENTER'],'size':240}),
  bars(4,6,'EXTRA CALORIES PER DAY',[row('UNPROCESSED',0,'grn',4,'baseline'),row('ULTRA-PROCESSED',508,'red',4,'+#')],600,'HALL ET AL. 2019'),
  comp(6,7,('brain','CALORIES','grn'),('mito','FOOD TYPE','amb'),stamps=[stp(6,'HALF TRUE','THE CLAIM','amb')]),
  clip('walk',7,8,[('Real food first','grn',7)],.9),
  end(8,'MYTH CHECK',[["Half",'ink'],["*true*.",'amb'],["Send this.",'ink']],'Send this.','HALL ET AL. 2019 · SMALL STUDY',tagcol='amb')],
 "Is a calorie just a calorie? In an NIH inpatient trial, people offered ultra-processed meals ate about 500 more calories a day and gained about 2 lb in 2 weeks vs matched unprocessed meals.\nWhat's one processed food you could swap?\nSource: Hall et al., Cell Metabolism 2019 (randomized crossover, n = 20, mean age 31). Small study, 2 weeks per diet.\nSend this to someone who counts calories but eats out of packets.\n#osteoathletic #nutrition #ultraprocessed #weightloss #mythbusting",tagcol='amb')

# 712 Arem upper limit (MYSTERY)
V('OA-712','mystery')
mk('OA-712','LONGEVITY_dose','LONGEVITY  #9','How much exercise|is *too much*?','grn','AREM ET AL. 2015 · JAMA INTERN MED',
 ["How much exercise is too much? And where does the benefit stop?","More is better, until it isn't. So where's the ceiling?","Researchers pooled data on six hundred sixty-one thousand adults, median age sixty-two, over fourteen years.","They compared people doing no exercise with people doing up to ten times the recommended minimum.","Benefit grew up to three to five times the minimum, about an hour a day: thirty-nine percent lower risk of death. Then it leveled off.","It's observational and self-reported. And even ten times the minimum showed no extra harm.","But the biggest jump came from doing anything at all: twenty percent lower risk, even below the guideline.","Start with some. Aim for the guideline. Up to an hour a day if you enjoy it.","Send this to someone who thinks more is always better."],
 [["How much exercise|is *too much*?","grn"],["Where's the|*ceiling*?","amb"],["*661,137* adults,|*14* years.","ice"],["Up to *10×*|the minimum.","ice"],["Peak: *3-5×*.|*-39 %*.","grn"],["No extra|*harm* at 10×.","amb"],["Any activity:|*-20 %*.","grn"],["Some, then|*more*.","grn"],None],
 [["DOSE","exercise","grn"],None,["POOLED","n = 661,137","ice"],["FOLLOW-UP","14 years","ice"],["3-5× MIN","-39 %","grn"],["TYPE","association","amb"],None,["TRY IT","build up","grn"],None],
 [["ILLUSTRATION",""],None,["AREM ET AL. 2015","JAMA INTERN MED"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","SELF-REPORTED"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart'),WALK,
 [img('heart',0,2,[('Where does it stop?','amb',0)]),
  paper(2,4,'JAMA INTERN MED · 2015','Leisure time physical activity and mortality: a detailed pooled analysis of the dose-response relationship','AREM ET AL.',{'to':661137,'sub':['ADULTS · MEDIAN AGE 62'],'size':170}),
  bars(4,6,'LOWER RISK OF DEATH',[row('BELOW MINIMUM',20,'ice',4,'-# %'),row('1-2× MINIMUM',31,'ice',4,'-# %'),row('3-5× MINIMUM',39,'grn',4,'-# %')],45,'AREM ET AL. 2015 · RELATIVE'),
  img('heart',6,7,[('Any activity: -20 %','grn',6)]),clip('walk',7,8,[('Some, then more','grn',7)],.9),
  end(8,'LONGEVITY',[["Some",'ink'],["*beats* none.",'grn'],["Send this.",'ink']],'Send this.','AREM ET AL. 2015 · ASSOCIATION')],
 "How much exercise is enough? In 661,137 adults, the longevity benefit peaked at 3-5 times the minimum guideline (39% lower risk of death), with no extra harm even at 10 times.\nHow much do you exercise per week?\nSource: Arem et al., JAMA Internal Medicine 2015 (pooled cohorts, n = 661,137, median age 62, 14 years). Association, not causation; self-reported.\nSend this to someone who thinks more is always better.\n#osteoathletic #longevity #exercise #healthyaging #over50",tagcol='grn')

# 713 Myers treadmill (SCENE)
V('OA-713','scene')
mk('OA-713','HEART_treadmill','HEART  #20','The treadmill test|*predicts more*.','grn','MYERS ET AL. 2002 · NEJM',
 ["The treadmill test at your checkup. Just a formality?","You walk until you can't, and nobody explains the number. But that number matters.","Researchers followed six thousand two hundred thirteen men referred for treadmill testing, for about six years.","They compared fitness on the treadmill with smoking, high blood pressure, diabetes and other risk factors.","Exercise capacity was the strongest predictor of death. Each one-level gain in fitness meant twelve percent better survival.","These were men referred by their doctors, mostly veterans. It's observational.","But fitness can be trained, unlike age. Therefore, it's a number worth moving.","Ask for your fitness number in METs at your next test. Then train to beat it.","Send this to someone with a stress test coming up."],
 [["The treadmill test|*predicts more*.","grn"],["That number|*matters*.","amb"],["*6,213* men,|*6* years.","ice"],["Fitness vs|*risk factors*.","ice"],["+1 MET:|*+12 %* survival.","grn"],["Referred men.|*Observational*.","amb"],["Fitness is|*trainable*.","grn"],["Ask for|your *METs*.","grn"],None],
 [["FITNESS","METs","grn"],None,["COHORT","n = 6,213","ice"],["COMPARE","risk factors","ice"],["PER MET","+12 %","grn"],["TYPE","association","amb"],None,["TRY IT","know METs","grn"],None],
 [["ILLUSTRATION",""],None,["MYERS ET AL. 2002","NEJM"],None,["SURVIVAL PER 1 MET",""],["OBSERVATIONAL","MEN ONLY"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),C(run='run'),
 [clip('run',0,2,[('Just a formality?','amb',0)],.8),
  paper(2,4,'N ENGL J MED · 2002','Exercise capacity and mortality among men referred for exercise testing','MYERS ET AL.',{'to':6213,'sub':['MEN · TREADMILL TESTED'],'size':200}),
  ring(4,6,.12,'+12 %',['SURVIVAL','PER 1 MET OF FITNESS'],'grn'),
  img('mito',6,7,[('Fitness is trainable','grn',6)]),clip('run',7,8,[('Ask for your METs','grn',7)],.8),
  end(8,'HEART',[["Know",'ink'],["*your* number.",'grn'],["Send this.",'ink']],'Send this.','MYERS ET AL. 2002 · ASSOCIATION')],
 "Treadmill fitness and survival: in 6,213 men referred for exercise testing, exercise capacity was the strongest predictor of death, and each 1-MET gain meant 12% better survival.\nDo you know your fitness in METs?\nSource: Myers et al., NEJM 2002 (cohort, n = 6,213 men, ~6 years). Association, not causation.\nSend this to someone with a stress test coming up.\n#osteoathletic #hearthealth #fitness #longevity #over50",tagcol='grn')

# 714 Uusi-Rasi vit D vs exercise (VERSUS)
V('OA-714','versus')
mk('OA-714','FALLS_vitdex','FALLS  #5','Vitamin D|*or balance training*?','ice','UUSI-RASI ET AL. 2015 · JAMA INTERN MED',
 ["Vitamin D pills, or balance training? Which protects you from a bad fall?","One takes a second a day. The other takes work. Choose.","Finnish researchers randomized four hundred nine women aged seventy to eighty who had fallen in the past year.","Two years of vitamin D, exercise, both, or neither.","Neither cut the number of falls. But exercise roughly halved the number of women injured in falls. Vitamin D didn't.","Only exercise improved strength and balance. This was women only, in Finland.","So the pill was easier, but the work protected them.","Train strength and balance twice a week. Ask your doctor whether you need vitamin D at all.","Send this to someone who takes vitamin D but skips exercise."],
 [["Vitamin D|*or balance training*?","ice"],["Easy pill or|*work*?","amb"],["*409* women,|70-80.","ice"],["Vitamin D,|*exercise*, both.","ice"],["Injured fallers:|*about half*.","grn"],["Women only.|*Finland*.","amb"],["Work|*protected*.","grn"],["Train *2×*|a week.","grn"],None],
 [["FALLS","injuries","ice"],["QUIZ","choose","amb"],["RCT","n = 409","ice"],["DURATION","2 years","ice"],["INJURED","HR 0.47","grn"],["VITAMIN D","no effect","amb"],None,["TRY IT","2× week","grn"],None],
 [["ILLUSTRATION",""],None,["UUSI-RASI ET AL. 2015","JAMA INTERN MED · RCT"],None,["INJURED FALLERS · RELATIVE",""],["WOMEN 70-80",""],None,["OUR TAKEAWAY",NMA]],
 IM(osteo='bone_osteo',ankle='ankle'),C(step='stepup'),
 [comp(0,2,('osteo','VITAMIN D','ice'),('ankle','TRAINING','ice')),
  paper(2,4,'JAMA INTERN MED · 2015','Exercise and vitamin D in fall prevention among older women: a randomized clinical trial','UUSI-RASI ET AL.',{'to':409,'sub':['WOMEN · AGE 70-80'],'size':220}),
  cards(4,6,[('ALL FALLS','No change','amb','~',4),('INJURED FALLERS','About half with exercise','grn','✓',4),('VITAMIN D','No effect on injuries','amb','~',4)]),
  img('ankle',6,7,[('The work protected them','grn',6)]),clip('step',7,8,[('Train 2x a week','grn',7)],.8),
  end(8,'FALLS',[["Train",'ink'],["*over* pills.",'grn'],["Send this.",'ink']],'Send this.','UUSI-RASI ET AL. 2015 · '+NMA)],
 "Vitamin D or exercise for falls? In 409 women aged 70-80, neither cut the number of falls, but exercise roughly halved the number of women injured in falls; vitamin D did not.\nDo you train balance?\nSource: Uusi-Rasi et al., JAMA Internal Medicine 2015 (RCT, n = 409, 2 years). Women only. Talk to your doctor about vitamin D.\nSend this to someone who takes vitamin D but skips exercise.\n#osteoathletic #falls #vitamind #balance #over70")

# 715 Coenen occupational PA (MYTH)
V('OA-715','myth')
mk('OA-715','MC44_jobworkout','MYTH CHECK  #44','My job is|my *workout*?','red','COENEN ET AL. 2018 · BJSM',
 ["My job keeps me on my feet all day. That's my workout.","Many people say it. But work and exercise may not be the same.","Researchers pooled seventeen studies with one hundred ninety-three thousand six hundred ninety-six people.","They compared people with highly physical jobs to people with mostly seated jobs.","Men with highly physical jobs had an eighteen percent higher risk of early death, even after accounting for leisure exercise.","It's observational. Physical jobs often come with lower income, stress, and smoking.","One possible reason: long hours of heavy work without recovery strain the body. Therefore the myth, my job counts as training? Unlikely.","Physical job? Still add short, planned sessions: some strength, some brisk cardio, and real rest.","Send this to someone who says work is their gym."],
 [["My job is|my *workout*?","red"],["Not the *same*?","amb"],["*17* studies,|*193,696* people.","ice"],["Physical vs|*seated* jobs.","ice"],["Men:|*+18 %* risk.","red"],["*Observational*.|Many confounders.","amb"],["Verdict:|*unlikely*.","red"],["Add *planned*|training.","grn"],None],
 [["WORK","activity","red"],["CLAIM","job = workout","red"],["META","17 studies","ice"],["COMPARE","job type","ice"],["MEN","+18 %","red"],["TYPE","association","amb"],["VERDICT","unlikely","red"],["TRY IT","planned sessions","grn"],None],
 [["ILLUSTRATION",""],None,["COENEN ET AL. 2018","BR J SPORTS MED · META"],None,["EARLY DEATH · RELATIVE · HR 1.18",""],["OBSERVATIONAL","CONFOUNDERS"],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 IM(lumbar='lumbar',heart='heart'),C(walk='carry',dl='deadlift'),
 [clip('walk',0,2,[('On my feet all day','red',0)],.9),
  paper(2,4,'BR J SPORTS MED · 2018','Do highly physically active workers die early? A systematic review with meta-analysis of data from 193 696 participants','COENEN ET AL.',{'to':193696,'sub':['WORKERS · 17 STUDIES'],'size':170}),
  bars(4,6,'RISK OF EARLY DEATH · MEN',[row('SEATED JOBS',100,'ice',4,'reference'),row('PHYSICAL JOBS',118,'red',4,'+18 %')],140,'COENEN ET AL. 2018 · RELATIVE'),
  comp(6,7,('lumbar','WORK','amb'),('heart','TRAINING','grn'),stamps=[stp(6,'UNLIKELY','THE CLAIM','red')]),
  clip('dl',7,8,[('Add planned training','grn',7)],.7),
  end(8,'MYTH CHECK',[["Work",'ink'],["*isn't* training.",'grn'],["Send this.",'ink']],'Send this.','COENEN ET AL. 2018 · ASSOCIATION',tagcol='red')],
 "Does a physical job count as exercise? A meta-analysis of 193,696 people found men with highly physical jobs had an 18% higher risk of early death than men with seated jobs, even after accounting for leisure exercise.\nIs your job physical?\nSource: Coenen et al., Br J Sports Med 2018 (meta-analysis, 17 studies). Association, not causation - income, stress and smoking may play a role.\nSend this to someone who says work is their gym.\n#osteoathletic #exercise #work #mythbusting #over40",tagcol='red')

# 716 Felson weight loss knee OA (MYSTERY)
V('OA-716','mystery')
mk('OA-716','KNEE_weightloss','KNEE  #14','A small weight loss.|*A big knee effect*.','grn','FELSON ET AL. 1992 · ANN INTERN MED',
 ["Small weight loss, big change for your knees? It sounds too simple.","Knee arthritis feels like wear and tear you can't stop. But one group of women changed their odds.","The Framingham study examined seven hundred ninety-six women and tracked their weight over ten years.","They compared women who lost weight with women whose weight stayed the same or rose.","Losing about eleven pounds was linked to more than fifty percent lower odds of developing painful knee arthritis.","It's observational and in women only. Weight gain raised the odds a little.","One possible reason: every step loads the knee with a multiple of your body weight.","If you carry extra weight, aim to lose ten pounds slowly. Keep your strength training while you do.","Send this to someone with knee pain who's thinking about losing weight."],
 [["A small weight loss.|*A big knee effect*.","grn"],["Wear and tear|you *can* change?","amb"],["*796* women,|*10* years.","ice"],["Lost vs|*kept or gained*.","ice"],["About 11 lb:|*-50 %* odds.","grn"],["*Women only*.|Observational.","amb"],["One possible|*reason*.","amb"],["Lose *10 lb*,|keep strength.","grn"],None],
 [["KNEE OA","weight","grn"],None,["COHORT","n = 796","ice"],["PERIOD","10 years","ice"],["ODDS","OR 0.46","grn"],["TYPE","association","amb"],None,["TRY IT","-10 lb","grn"],None],
 [["ILLUSTRATION",""],None,["FELSON ET AL. 1992","ANN INTERN MED · FRAMINGHAM"],None,["ODDS OF KNEE OA · RELATIVE",""],["OBSERVATIONAL","WOMEN ONLY"],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 IM(knee='knee_acl',hip='hip'),C(step='stepup'),
 [img('knee',0,2,[('Too simple?','amb',0)]),
  paper(2,4,'ANN INTERN MED · 1992','Weight loss reduces the risk for symptomatic knee osteoarthritis in women: the Framingham Study','FELSON ET AL.',{'to':796,'sub':['WOMEN · FRAMINGHAM'],'size':220}),
  ring(4,6,.54,'-54 %',['ODDS OF KNEE OA','ABOUT 11 LB LOST'],'grn'),
  img('hip',6,7,[('One possible reason','amb',6)]),clip('step',7,8,[('Lose 10 lb, keep strength','grn',7)],.8),
  end(8,'KNEE',[["Lighter",'ink'],["*knees*.",'grn'],["Send this.",'ink']],'Send this.','FELSON ET AL. 1992 · ASSOCIATION')],
 "Weight loss and knee arthritis: in Framingham women, losing about 11 lb (2 BMI units) over 10 years was linked to more than 50% lower odds of developing painful knee osteoarthritis.\nWould 10 lb make a difference for you?\nSource: Felson et al., Annals of Internal Medicine 1992 (Framingham, n = 796 women). Association, not causation; women only.\nSend this to someone with knee pain who's thinking about losing weight.\n#osteoathletic #kneepain #osteoarthritis #weightloss #over50",tagcol='grn')

# 717 Hupin low dose 60+ (SCENE)
V('OA-717','scene')
mk('OA-717','LONGEVITY_lowdose60','LONGEVITY  #10','Over 60?|*Half the dose counts*.','grn','HUPIN ET AL. 2015 · BJSM',
 ["Over sixty and the full workout plan feels like too much?","He used to run. Now his knees complain, so he does nothing. That might be the costliest choice.","French researchers pooled nine cohort studies with one hundred twenty-two thousand four hundred seventeen adults aged sixty and older.","They looked at people doing less than the recommended weekly activity.","Even that low dose was linked to a twenty-two percent lower risk of death. More activity added more.","It's observational, and activity was self-reported.","But the first small step brought the biggest jump. Therefore, less than perfect is still worth it.","Start with ten minutes of brisk walking, most days. Add more when it feels easy.","Send this to someone over sixty who thinks it's too late."],
 [["Over 60?|*Half the dose counts*.","grn"],["Doing *nothing*|costs most.","amb"],["*9* cohorts,|*122,417* adults.","ice"],["*Below*|the guideline.","ice"],["Low dose:|*-22 %*.","grn"],["*Observational*.","amb"],["First step,|*biggest jump*.","grn"],["*10 minutes*,|most days.","grn"],None],
 [["AGE 60+","activity","grn"],None,["META","9 cohorts","ice"],["DOSE","below guideline","ice"],["DEATH","-22 %","grn"],["TYPE","association","amb"],None,["TRY IT","10 min walk","grn"],None],
 [["ILLUSTRATION",""],None,["HUPIN ET AL. 2015","BR J SPORTS MED · META"],None,["ALL-CAUSE DEATH · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',knee='knee_acl'),WALK,
 [img('knee',0,2,[('Too much?','amb',0)]),
  paper(2,4,'BR J SPORTS MED · 2015','Even a low-dose of moderate-to-vigorous physical activity reduces mortality by 22% in adults aged 60 years or older','HUPIN ET AL.',{'to':122417,'sub':['ADULTS 60+ · 9 COHORTS'],'size':180}),
  bars(4,6,'LOWER RISK OF DEATH',[row('LOW DOSE',22,'grn',4,'-# %'),row('HIGH DOSE',35,'grn',4,'-# %')],45,'HUPIN ET AL. 2015 · RELATIVE'),
  img('heart',6,7,[('First step, biggest jump','grn',6)]),clip('walk',7,8,[('10 minutes, most days','grn',7)],.9),
  end(8,'LONGEVITY',[["Start",'ink'],["*small*.",'grn'],["Send this.",'ink']],'Send this.','HUPIN ET AL. 2015 · ASSOCIATION')],
 "Exercise after 60: in 122,417 adults aged 60+, even a low dose of moderate-to-vigorous activity, below the guideline, was linked to 22% lower risk of death.\nWhat's your smallest daily habit?\nSource: Hupin et al., Br J Sports Med 2015 (meta-analysis, 9 cohorts, ~10 years). Association, not causation.\nSend this to someone over sixty who thinks it's too late.\n#osteoathletic #longevity #over60 #walking #healthyaging",tagcol='grn')

# 718 Weston HIIT (VERSUS)
V('OA-718','versus')
mk('OA-718','HEART_hiit','HEART  #21','Steady cardio|*or intervals*?','ice','WESTON ET AL. 2014 · BJSM',
 ["Steady jog, or hard intervals? Which builds your heart fitness faster?","Intervals sound risky for people with heart problems. Pick your side.","Australian researchers pooled ten studies with two hundred seventy-three patients.","All had heart disease, heart failure, high blood pressure, metabolic syndrome or obesity. They compared intervals with steady moderate cardio.","Intervals won. Fitness gains were almost double those of steady cardio.","These programs were supervised, and the studies were small.","So intensity mattered, even for patients. Therefore, ask about it, don't guess.","Heart condition? Ask your doctor or cardiac rehab team whether supervised intervals fit you.","Send this to someone in cardiac rehab."],
 [["Steady cardio|*or intervals*?","ice"],["Pick your|*side*.","amb"],["*10* studies,|*273* patients.","ice"],["Intervals vs|*steady*.","ice"],["Fitness gains:|*almost ×2*.","grn"],["*Supervised*.|Small studies.","amb"],["Intensity|*mattered*.","grn"],["Ask your|*rehab team*.","grn"],None],
 [["CARDIO","HIIT","ice"],["QUIZ","pick","amb"],["META","10 studies","ice"],["PATIENTS","n = 273","ice"],["VO2PEAK","~×2 gain","grn"],["SETTING","supervised","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["WESTON ET AL. 2014","BR J SPORTS MED · META"],None,["VO2PEAK GAIN",""],["SUPERVISED PROGRAMS",""],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),C(run='run'),
 [comp(0,2,('mito','STEADY','ice'),('heart','INTERVALS','ice')),
  paper(2,4,'BR J SPORTS MED · 2014','High-intensity interval training in patients with lifestyle-induced cardiometabolic disease','WESTON ET AL.',{'to':273,'sub':['PATIENTS · 10 STUDIES'],'size':220}),
  cards(4,6,[('INTERVALS','Almost double the gain','grn','✓',4),('STEADY CARDIO','Smaller gain','amb','~',4)]),
  img('heart',6,7,[('Intensity mattered','grn',6)]),clip('run',7,8,[('Ask your rehab team','grn',7)],.8),
  end(8,'HEART',[["Ask about",'ink'],["*intervals*.",'grn'],["Send this.",'ink']],'Send this.','WESTON ET AL. 2014 · '+NMA)],
 "HIIT for heart patients: in a meta-analysis of 10 studies (n = 273) with heart disease, high blood pressure, metabolic syndrome or obesity, interval training almost doubled fitness gains vs steady moderate cardio.\nHave you tried intervals?\nSource: Weston et al., Br J Sports Med 2014 (meta-analysis). Supervised programs, small studies. Talk to your doctor first.\nSend this to someone in cardiac rehab.\n#osteoathletic #hiit #hearthealth #cardiacrehab #over50")

# 719 Ross non-responders (MYTH)
V('OA-719','myth')
mk('OA-719','MC45_nonresponder','MYTH CHECK  #45','"Exercise just|*doesn\'t work for me*"?','red','ROSS ET AL. 2015 · MAYO CLIN PROC',
 ["Some people just don't respond to exercise. Maybe you're one of them.","It's a comforting idea after months of no progress. But one trial tested it head-on.","Canadian researchers trained one hundred twenty-one sedentary adults with belly fat, average age fifty-three, five times a week for six months.","Three groups: short and easy, long and easy, or long and hard.","In the short, easy group, about four in ten didn't improve fitness. In the long, hard group: zero.","Small groups and one program design. Fitness was the only outcome counted.","Therefore the myth, some people can't improve? Wrong. They needed more dose.","Stuck? Add time or intensity. Make one session a week clearly harder.","Send this to someone who thinks exercise doesn't work for them."],
 [["\"Exercise just|*doesn't work for me*\"?","red"],["Tested|*head-on*.","amb"],["*121* adults,|avg *53*.","ice"],["Short-easy, long-easy,|*long-hard*.","ice"],["Non-responders:|*38 %* → *0 %*.","grn"],["*Small* groups.","amb"],["Verdict:|*wrong*.","red"],["Add *time*|or *intensity*.","grn"],None],
 [["RESPONSE","fitness","red"],["CLAIM","non-responder","red"],["RCT","n = 121","ice"],["DURATION","24 weeks","ice"],["HIGH DOSE","0 % non-resp.","grn"],["EVIDENCE","small groups","amb"],["VERDICT","wrong","red"],["TRY IT","more dose","grn"],None],
 [["ILLUSTRATION",""],None,["ROSS ET AL. 2015","MAYO CLIN PROC · RCT"],None,["NON-RESPONDERS · FITNESS",""],["SMALL GROUPS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),C(run='run'),
 [img('mito',0,2,[("Doesn't work for me?",'red',0)]),
  paper(2,4,'MAYO CLIN PROC · 2015','Separate effects of intensity and amount of exercise on interindividual cardiorespiratory fitness response','ROSS ET AL.',{'to':121,'sub':['ADULTS · AVG AGE 53'],'size':220}),
  bars(4,6,'NO FITNESS GAIN',[row('SHORT + EASY',38,'red',4,'# %'),row('LONG + EASY',18,'amb',4,'# %'),row('LONG + HARD',0,'grn',4,'# %')],45,'ROSS ET AL. 2015 · 15/39 · 9/51 · 0/31'),
  comp(6,7,('mito','LOW DOSE','amb'),('heart','HIGH DOSE','grn'),stamps=[stp(6,'WRONG','THE MYTH','red')]),
  clip('run',7,8,[('Add time or intensity','grn',7)],.8),
  end(8,'MYTH CHECK',[["Not you.",'ink'],["*The dose*.",'grn'],["Send this.",'ink']],'Send this.','ROSS ET AL. 2015 · '+NMA,tagcol='red')],
 "Are some people exercise non-responders? In 121 sedentary adults, 15 of 39 in a short, easy program didn't improve fitness, but in the long, hard program nobody failed to respond (0 of 31).\nHave you ever felt exercise doesn't work for you?\nSource: Ross et al., Mayo Clinic Proceedings 2015 (RCT, n = 121, mean age 53, 24 weeks). Small groups.\nSend this to someone who thinks exercise doesn't work for them.\n#osteoathletic #fitness #cardio #mythbusting #over40",tagcol='red')

# 720 Lee DC 2011 fitness vs weight (MYSTERY)
V('OA-720','mystery')
mk('OA-720','HEART_fitvsweight','HEART  #22','Same weight.|*Different risk*.','grn','LEE ET AL. 2011 · CIRCULATION',
 ["Same weight on the scale for years. But something else changed, and it mattered more.","The scale said nothing new. The treadmill told a different story.","Researchers followed fourteen thousand three hundred forty-five men, average age forty-four, with repeated fitness tests over six years.","Then they tracked deaths for about eleven more years, comparing changes in fitness and in weight.","Men who kept or improved fitness had thirty to forty percent lower risk of death. Each fitness level gained: fifteen percent. Weight change mattered much less.","It's observational, in mostly white, well-off men.","But fitness was the change that counted, whatever the scale did.","Track a fitness number, not just your weight. Time a one-mile walk every month.","Send this to someone who only watches the scale."],
 [["Same weight.|*Different risk*.","grn"],["The treadmill|*told more*.","amb"],["*14,345* men,|avg *44*.","ice"],["Fitness change vs|*weight change*.","ice"],["+1 MET:|*-15 %* risk.","grn"],["*Observational*.|Men only.","amb"],["Fitness|*counted*.","grn"],["Time a|*1-mile walk*.","grn"],None],
 [["FITNESS","change","grn"],None,["COHORT","n = 14,345","ice"],["TESTS","6.3 years apart","ice"],["PER MET","-15 %","grn"],["TYPE","association","amb"],None,["TRY IT","1-mile test","grn"],None],
 [["ILLUSTRATION",""],None,["LEE ET AL. 2011","CIRCULATION · ACLS"],None,["VS FITNESS LOSS · RELATIVE",""],["OBSERVATIONAL","MEN ONLY"],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',mito='mito'),WALK,
 [img('heart',0,2,[('The scale said nothing','amb',0)]),
  paper(2,4,'CIRCULATION · 2011','Long-term effects of changes in cardiorespiratory fitness and body mass index on all-cause and cardiovascular disease mortality in men','LEE ET AL.',{'to':14345,'sub':['MEN · AVG AGE 44'],'size':200}),
  bars(4,6,'LOWER RISK VS FITNESS LOSS',[row('FITNESS STABLE',30,'grn',4,'-# %'),row('FITNESS GAINED',39,'grn',4,'-# %')],45,'LEE ET AL. 2011 · RELATIVE'),
  img('mito',6,7,[('Fitness counted','grn',6)]),clip('walk',7,8,[('Time a 1-mile walk','grn',7)],.9),
  end(8,'HEART',[["Fitness",'ink'],["*over* the scale.",'grn'],["Send this.",'ink']],'Send this.','LEE ET AL. 2011 · ASSOCIATION')],
 "Fitness vs weight: in 14,345 men, keeping or improving fitness was linked to 30-39% lower risk of death, and each 1-MET gain to 15% lower risk, regardless of weight change.\nDo you track fitness or only weight?\nSource: Lee et al., Circulation 2011 (Aerobics Center Longitudinal Study, n = 14,345 men, mean age 44). Association, not causation.\nSend this to someone who only watches the scale.\n#osteoathletic #fitness #hearthealth #longevity #over40",tagcol='grn')

# 721 del Pozo Cruz steps dementia (SCENE)
V('OA-721','scene')
mk('OA-721','WALKING_dementia','WALKING  #6','Steps for|*your brain*.','grn','DEL POZO CRUZ ET AL. 2022 · JAMA NEUROL',
 ["Counting steps for your brain? Your watch may be tracking more than fitness.","She checks her steps every night, for her heart. But the brain showed up too.","Researchers gave wrist trackers to seventy-eight thousand four hundred thirty UK adults aged forty to seventy-nine, and followed them for about seven years.","They compared daily steps, and walking pace, with who developed dementia.","Around nine thousand eight hundred steps a day was linked to about half the dementia risk. Even three thousand eight hundred steps: twenty-five percent lower.","It's observational. Early brain changes might also reduce walking.","But faster steps showed the strongest link. Therefore, pace counts too.","Add one brisk thirty-minute walk a day. Walk like you're late.","Send this to someone who counts their steps."],
 [["Steps for|*your brain*.","grn"],["The brain|*showed up*.","amb"],["*78,430* adults,|*7* years.","ice"],["Steps and|*pace*.","ice"],["9,800 steps: *-50 %*.|3,800: *-25 %*.","grn"],["*Observational*.","amb"],["Pace|*counts*.","grn"],["Walk like|*you're late*.","grn"],None],
 [["STEPS","dementia","grn"],None,["COHORT","n = 78,430","ice"],["TRACKER","wrist","ice"],["9,800 STEPS","-50 %","grn"],["TYPE","association","amb"],None,["TRY IT","brisk 30 min","grn"],None],
 [["ILLUSTRATION",""],None,["DEL POZO CRUZ ET AL. 2022","JAMA NEUROL · UK BIOBANK"],None,["DEMENTIA RISK · RELATIVE",""],["OBSERVATIONAL","NOT CAUSE"],None,["OUR TAKEAWAY",NMA]],
 IM(brain='brain'),WALK,
 [img('brain',0,2,[('More than fitness','amb',0)]),
  paper(2,4,'JAMA NEUROLOGY · 2022','Association of daily step count and intensity with incident dementia in 78 430 adults living in the UK','DEL POZO CRUZ ET AL.',{'to':78430,'sub':['ADULTS · AGE 40-79'],'size':180}),
  bars(4,6,'LOWER DEMENTIA RISK',[row('3,800 STEPS',25,'ice',4,'-# %'),row('9,800 STEPS',50,'grn',4,'-# %')],60,'DEL POZO CRUZ ET AL. 2022 · RELATIVE'),
  img('brain',6,7,[('Pace counts','grn',6)]),clip('walk',7,8,[("Walk like you're late",'grn',7)],.9),
  end(8,'WALKING',[["Walk",'ink'],["*for your brain*.",'grn'],["Send this.",'ink']],'Send this.','DEL POZO CRUZ ET AL. 2022 · ASSOCIATION')],
 "Steps and dementia: in 78,430 UK adults with wrist trackers, about 9,800 steps a day was linked to 50% lower dementia risk, and even 3,800 steps to 25% lower.\nHow many steps do you average?\nSource: del Pozo Cruz et al., JAMA Neurology 2022 (UK Biobank, n = 78,430, age 40-79, ~7 years). Association, not causation.\nSend this to someone who counts their steps.\n#osteoathletic #walking #dementia #brainhealth #over50",tagcol='grn')

# 722 Naci exercise vs drugs (VERSUS)
V('OA-722','versus')
mk('OA-722','LONGEVITY_exvsdrugs','LONGEVITY  #11','Exercise|*vs drugs*.','ice','NACI & IOANNIDIS 2013 · BMJ',
 ["Pills or exercise. For people with heart disease or after a stroke, which saves more lives?","Drugs have the big trials. Exercise has the reputation. Pick one.","Researchers combined three hundred five randomized trials with three hundred thirty-nine thousand two hundred seventy-four people.","They compared exercise and drug treatments on death rates in four conditions.","For heart disease and prediabetes: no clear difference. After a stroke, exercise beat the drugs.","Far fewer people were in exercise trials. This doesn't mean you can stop your medication.","But exercise held its own against medicine. Therefore, it belongs in the treatment plan.","Ask your doctor for a referral to cardiac or stroke rehab. Take your meds, and move.","Send this to someone recovering from a stroke or heart attack."],
 [["Exercise|*vs drugs*.","ice"],["Pick *one*.","amb"],["*305* trials,|*339,274* people.","ice"],["Death rates,|*4 conditions*.","ice"],["Heart: *tie*.|Stroke: *exercise*.","grn"],["Don't *stop*|your meds.","amb"],["Exercise|*held its own*.","grn"],["Ask for|*rehab*.","grn"],None],
 [["EXERCISE","vs drugs","ice"],["QUIZ","pick","amb"],["META","305 RCTs","ice"],["OUTCOME","death","ice"],["STROKE","exercise ahead","grn"],["CAVEAT","few ex. trials","amb"],None,["TRY IT","rehab","grn"],None],
 [["ILLUSTRATION",""],None,["NACI & IOANNIDIS 2013","BMJ · NETWORK META"],None,["MORTALITY",""],["FEWER EXERCISE TRIALS",""],None,["OUR TAKEAWAY",NMA]],
 IM(heart='heart',brain='brain'),WALK,
 [comp(0,2,('heart','PILLS','ice'),('brain','EXERCISE','ice')),
  paper(2,4,'BMJ · 2013','Comparative effectiveness of exercise and drug interventions on mortality outcomes','NACI & IOANNIDIS',{'to':305,'sub':['TRIALS · 339,274 PEOPLE'],'size':240}),
  cards(4,6,[('HEART DISEASE','No clear difference','ice','~',4),('PREDIABETES','No clear difference','ice','~',4),('AFTER STROKE','Exercise ahead','grn','✓',4)]),
  img('brain',6,7,[('Exercise held its own','grn',6)]),clip('walk',7,8,[('Ask for rehab','grn',7)],.9),
  end(8,'LONGEVITY',[["Meds",'ink'],["*and* movement.",'grn'],["Send this.",'ink']],'Send this.','NACI & IOANNIDIS 2013 · '+NMA)],
 "Exercise vs drugs: across 305 trials (n = 339,274), exercise and drugs showed no clear difference in deaths for heart disease and prediabetes, and exercise came out ahead after stroke.\nHas a doctor ever prescribed you exercise?\nSource: Naci & Ioannidis, BMJ 2013 (network meta-analysis). Far fewer exercise trials. Never stop medication without your doctor.\nSend this to someone recovering from a stroke or heart attack.\n#osteoathletic #exerciseismedicine #stroke #hearthealth #over50")

# 723 Rantanen grip (MYSTERY)
V('OA-723','mystery')
mk('OA-723','SIGNALS_grip','STRENGTH SIGNALS  #4','Grip at 50,|*life at 75*.','grn','RANTANEN ET AL. 1999 · JAMA',
 ["Grip strength at fifty. What could it predict twenty-five years later?","A handshake seems like small talk. But researchers kept score for decades.","They measured grip strength in six thousand eighty-nine healthy men aged forty-five to sixty-eight in Hawaii.","Then they followed them for twenty-five years and recorded who struggled with daily tasks.","Men in the weakest third had about twice the risk of disability in old age.","It's observational, men only, all Japanese-American. Grip mostly reflects overall strength.","But the signal showed up decades early. Therefore, midlife is the time to build strength.","Squeeze a towel or carry heavy bags. Train grip and full-body strength twice a week.","Send this to someone with a weak handshake."],
 [["Grip at 50,|*life at 75*.","grn"],["Researchers|*kept score*.","amb"],["*6,089* men,|45-68.","ice"],["*25 years*|later.","ice"],["Weakest third:|*×2* risk.","red"],["*Observational*.|Men only.","amb"],["Build it|*in midlife*.","grn"],["Carry *heavy*,|2× a week.","grn"],None],
 [["GRIP","disability","grn"],None,["COHORT","n = 6,089","ice"],["FOLLOW-UP","25 years","ice"],["WEAKEST","×2 risk","red"],["TYPE","association","amb"],None,["TRY IT","carries","grn"],None],
 [["ILLUSTRATION",""],None,["RANTANEN ET AL. 1999","JAMA · HONOLULU HEART"],None,["DISABILITY · RELATIVE",""],["OBSERVATIONAL","MEN ONLY"],None,["OUR TAKEAWAY",NMA]],
 IM(hand='hand',fiber='fiber'),C(walk='carry'),
 [img('hand',0,2,[('A handshake','amb',0)]),
  paper(2,4,'JAMA · 1999','Midlife hand grip strength as a predictor of old age disability','RANTANEN ET AL.',{'to':6089,'sub':['MEN · AGE 45-68'],'size':200}),
  bars(4,6,'DISABILITY RISK IN OLD AGE',[row('STRONGEST THIRD',1,'grn',4,'×1'),row('WEAKEST THIRD',2,'red',4,'about ×2')],2.5,'RANTANEN ET AL. 1999 · 25 YEARS'),
  img('fiber',6,7,[('Build it in midlife','grn',6)]),clip('walk',7,8,[('Carry heavy, 2x a week','grn',7)],.9),
  end(8,'STRENGTH SIGNALS',[["Grip",'ink'],["*now*.",'grn'],["Send this.",'ink']],'Send this.','RANTANEN ET AL. 1999 · ASSOCIATION')],
 "Grip strength in midlife: in 6,089 healthy men aged 45-68, those in the weakest third of grip strength had about twice the risk of disability 25 years later.\nHow strong is your grip?\nSource: Rantanen et al., JAMA 1999 (Honolulu Heart Program, n = 6,089 men). Association, not causation; Japanese-American men only.\nSend this to someone with a weak handshake.\n#osteoathletic #gripstrength #strengthtraining #healthyaging #over50",tagcol='grn')
