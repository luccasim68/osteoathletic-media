from specs_e import *
for _k in [k for k in S if k<'OA-614']: del S[_k]
SH={}
def V(i,s): SH[i]=s
def stp(at,text,sub,col,x=540,y=1250): return {'at':at,'text':text,'sub':sub,'col':col,'x':x,'y':y}

# 614 Feland stretch hold (SCENE)
V('OA-614','scene')
mk('OA-614','MOBILITY_60s','MOBILITY  #1','Stretching after 65?|*Hold it longer*.','grn','FELAND ET AL. 2001 · PHYS THER',
 ["Every morning you stretch your hamstrings. But they still feel tight.","Maybe it's not the stretch. Maybe it's the clock.","Researchers worked with sixty-two adults, average age eighty-five, with tight hamstrings.","They stretched five days a week for six weeks. Fifteen, thirty, or sixty seconds per hold.","The sixty-second group gained the most range. And kept it longest after they stopped.","Small study, very old adults, one muscle group. But the pattern was clear.","Therefore, if you're older, short holds may not be enough.","Tonight: four holds of sixty seconds per leg. Easy tension, no pain.","Send this to someone who stretches every day and stays stiff."],
 [["Stretching after 65?|*Hold it longer*.","grn"],["Maybe it's|the *clock*.","amb"],["*62* adults,|avg *85*.","ice"],["*15*, *30* or *60*|seconds.","ice"],["*60 s*: most|range gained.","grn"],["*Small* study.","amb"],["Short holds:|*not enough*?","amb"],["*4 × 60 s*|per leg.","grn"],None],
 [["STRETCH","hold time","grn"],["IDEA","duration","amb"],["RCT","n = 62","ice"],["DOSE","5×/wk, 6 wk","ice"],["60 S","best","grn"],["EVIDENCE","small","amb"],None,["TRY IT","4×60 s","grn"],None],
 [["ILLUSTRATION",""],None,["FELAND ET AL. 2001","PHYS THER · RCT"],None,["KNEE EXTENSION RANGE",""],["AGE 65-97",""],None,["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'back':rd('a_backline.png')},{'lunge':{'src':'v_lunge.mp4'}},
 [img('back',0,2,[('Still tight?','amb',0)]),paper(2,4,'PHYSICAL THERAPY · 2001','The effect of duration of stretching of the hamstring muscle group for increasing range of motion in people aged 65 years or older','FELAND ET AL.',{'to':62,'sub':['ADULTS · AVG AGE 85'],'size':220}),
  bars(4,6,'RANGE GAINED · BY HOLD TIME',[row('15 SECONDS',1,'gry',4,'least'),row('30 SECONDS',2,'amb',4,'more'),row('60 SECONDS',3,'grn',4,'most')],3.4,'FELAND ET AL. 2001 · RANK ORDER',x0=480,w=470),
  img('thigh',6,7,[('Small study','amb',6)]),clip('lunge',7,8,[('4 × 60 s per leg','grn',7)],.6),
  end(8,'MOBILITY',[["Longer",'ink'],["*holds*.",'grn'],["Send this.",'ink']],'Send this.','FELAND ET AL. 2001 · '+NMA)],
 "Stretching after 65: in adults with an average age of 85, 60-second hamstring holds gained more range than 15 or 30 seconds, and kept it longer.\nHow long do you usually hold a stretch?\nSource: Feland et al., Physical Therapy 2001 (RCT, n = 62, age 65-97). Small study, one muscle group.\nSend this to someone who stretches every day and stays stiff.\n#osteoathletic #stretching #mobility #flexibility #over60",tagcol='grn')

# 615 Afonso strength vs stretch (MYTH)
V('OA-615','myth')
mk('OA-615','MC20_strengthrom','MYTH CHECK  #20','Want flexibility?|*Lift weights*.','grn','AFONSO ET AL. 2021 · HEALTHCARE',
 ["Want to be more flexible? Everyone says: stretch.","But what if lifting weights works just as well?","Researchers pooled eleven randomized trials. Four hundred fifty-two people.","They compared strength training head to head with stretching.","The result: no meaningful difference in range of motion.","The trials were small and mixed. So this is a tie, not a knockout.","Therefore, the myth that only stretching makes you flexible? Wrong.","Train through a full range. Deep squats, long lunges, slow lowering.","Send this to someone who hates stretching."],
 [["Want flexibility?|*Lift weights*.","grn"],["Myth: only|*stretching* works.","red"],["*11* trials,|*452* people.","ice"],["Strength vs|*stretching*.","ice"],["Range:|*no difference*.","grn"],["Small trials.|A *tie*.","amb"],["Verdict:|*wrong*.","red"],["*Full range*|reps.","grn"],None],
 [["FLEXIBILITY","myth","red"],["CLAIM","stretch only","red"],["META","11 RCTs","ice"],["COMPARE","head to head","ice"],["ROM","similar","grn"],["EVIDENCE","small trials","amb"],["VERDICT","wrong","red"],["TRY IT","full range","grn"],None],
 [["ILLUSTRATION",""],None,["AFONSO ET AL. 2021","HEALTHCARE · META"],None,["RANGE OF MOTION",""],None,["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'fiber':rd('a_fiber.png')},{'sq':{'src':'v_squat.mp4'},'lunge':{'src':'v_lunge.mp4'}},
 [clip('lunge',0,2,[('Only stretching?','red',1)],.6),paper(2,4,'HEALTHCARE · 2021','Strength training versus stretching for improving range of motion: a systematic review and meta-analysis','AFONSO ET AL.',{'to':452,'sub':['PARTICIPANTS'],'size':220}),
  {'type':'compare','from':4,'to':7,'left':{'img':'fiber','label':'STRENGTH','col':'grn','at':4},'right':{'img':'thigh','label':'STRETCH','col':'ice','at':4},'stamps':[stp(4,'TIE','RANGE OF MOTION','grn'),stp(6,'WRONG','THE MYTH','red',540,1420)]},
  clip('sq',7,8,[('Full range reps','grn',7)],.6),
  end(8,'MYTH CHECK',[["Strong",'ink'],["*and* flexible.",'grn'],["Send this.",'ink']],'Send this.','AFONSO ET AL. 2021 · '+NMA,tagcol='red')],
 "Strength training vs stretching for flexibility: a meta-analysis of 11 randomized trials found no meaningful difference in range of motion.\nDo you stretch, lift, or both?\nSource: Afonso et al., Healthcare 2021 (meta-analysis, 11 RCTs, n = 452). Trials were small, so this is a tie, not a knockout.\nSend this to someone who hates stretching.\n#osteoathletic #flexibility #strengthtraining #mobility #mythbusting",tagcol='red')

# 616 Paterson shoes (VERSUS)
V('OA-616','versus')
mk('OA-616','KNEE_shoes','KNEE  #7','Knee arthritis:|*which shoe*?','ice','PATERSON ET AL. 2021 · ANN INTERN MED',
 ["Barefoot-style shoes or sturdy sneakers. Which one is better for arthritic knees?","Pick one in your head. Now let's see.","Researchers gave one hundred sixty-four people over fifty with knee arthritis one of two shoes.","Flat, flexible shoes. Or stable, supportive shoes with arch support. Six hours a day, six months.","The winner: supportive shoes. Fifty-eight percent had less walking pain, versus forty percent.","There was no group in their usual shoes. And function scores were similar.","But if your knees hurt, the sturdy shoe had the edge.","Check your daily shoe tonight. Thick, stable sole, some arch support.","Send this to someone with knee pain who walks a lot."],
 [["Knee arthritis:|*which shoe*?","ice"],["*Pick one*.","amb"],["*164* people,|50+.","ice"],["Flat vs|*supportive*.","ice"],["Supportive:|*58 %* vs *40 %*.","grn"],["Function:|*similar*.","amb"],["Edge:|*sturdy shoe*.","grn"],["Check your|*daily shoe*.","grn"],None],
 [["KNEE OA","shoes","ice"],["QUIZ","pick one","amb"],["RCT","n = 164","ice"],["WEAR","6 h/day, 6 mo","ice"],["LESS PAIN","58 vs 40 %","grn"],["FUNCTION","similar","amb"],None,["TRY IT","check shoe","grn"],None],
 [["ILLUSTRATION",""],None,["PATERSON ET AL. 2021","ANN INTERN MED · RCT"],None,["WALKING PAIN","HARVARD HEALTH SUMMARY"],["NO USUAL-SHOE GROUP",""],None,["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'ankle':rd('a_ankle.png'),'pl':rd('a_plantar.png')},{'walk':{'src':'v_carry.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'pl','label':'FLAT','col':'ice','at':0},'right':{'img':'ankle','label':'SUPPORTIVE','col':'ice','at':0}},
  paper(2,4,'ANN INTERN MED · 2021','The effect of flat flexible versus stable supportive shoes on knee osteoarthritis symptoms','PATERSON ET AL. · AGE 50+',{'to':164,'sub':['PATIENTS'],'size':220}),
  bars(4,7,'LESS WALKING PAIN · 6 MONTHS',[row('FLAT FLEXIBLE',40,'gry',4,'# %'),row('STABLE SUPPORTIVE',58,'grn',4,'# %')],70,'PATERSON ET AL. 2021',stamps=[stp(4.6,'WINNER','SUPPORTIVE','grn',780,1300)]),
  clip('walk',7,8,[('Check your daily shoe','grn',7)],.9),
  end(8,'KNEE',[["Sturdy",'ink'],["shoes *help*.",'grn'],["Send this.",'ink']],'Send this.','PATERSON ET AL. 2021 · '+NMA)],
 "Best shoes for knee arthritis: stable supportive shoes beat flat flexible shoes for walking pain in a 6-month randomized trial (58 % vs 40 % improved).\nWhat shoes do you walk in most?\nSource: Paterson et al., Annals of Internal Medicine 2021 (RCT, n = 164, age 50+). No usual-shoe control group; function was similar.\nSend this to someone with knee pain who walks a lot.\n#osteoathletic #kneepain #osteoarthritis #shoes #over50")

# 617 INVEST vest (MYSTERY)
V('OA-617','mystery')
mk('OA-617','BONES_vest','BONES  #16','Dieting after 60?|Your *bones* pay.','red','BEAVERS ET AL. 2025 · JAMA NETW OPEN',
 ["They lost the weight. Their hips lost bone anyway. Even with the fix.","Here's the puzzle researchers tried to solve.","One hundred fifty adults, average age sixty-six, with obesity, all aiming to lose ten percent of body weight.","One group dieted only. One added a weighted vest, about seven hours a day. One added strength training.","All three groups lost about ten percent. And all three lost hip bone at a similar rate.","Neither the vest nor the lifting stopped it. That surprised the researchers.","But this doesn't mean skip lifting. It means weight loss after sixty needs a bone plan.","Losing weight after sixty? Ask your doctor about a bone scan before and after.","Send this to someone on a diet after sixty."],
 [["Dieting after 60?|Your *bones* pay.","red"],["The *puzzle*.","amb"],["*150* adults,|avg *66*.","ice"],["Diet, *vest*,|or *lifting*.","ice"],["All three:|*hip bone lost*.","red"],["Vest, lifting:|*didn't stop it*.","amb"],["Weight loss needs|a *bone plan*.","amb"],["Ask for a|*bone scan*.","grn"],None],
 [["WEIGHT LOSS","bone","red"],["QUESTION","fix?","amb"],["RCT","n = 150","ice"],["ARMS","3","ice"],["HIP BMD","down in all","red"],["VEST","no effect","amb"],None,["TRY IT","bone scan","grn"],None],
 [["ILLUSTRATION",""],None,["BEAVERS ET AL. 2025","JAMA NETW OPEN · INVEST"],None,["12 MONTHS",""],None,["OUR TAKEAWAY",""],["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png'),'osteo':rd('a_bone_osteo.png')},{'dl':{'src':'v_deadlift.mp4'},'walk':{'src':'v_carry.mp4'}},
 [img('osteo',0,2,[('Even with the fix','red',0)]),paper(2,3,'JAMA NETWORK OPEN · 2025','Weighted vest use or resistance exercise to offset weight loss-associated bone loss in older adults','BEAVERS ET AL. · INVEST',{'to':150,'sub':['ADULTS · AVG 66'],'size':220}),
  img('hip',3,4,[('Diet · vest · lifting','ice',3)]),cards(4,6,[('DIET ONLY','Hip bone lost','red','!',4),('DIET + VEST','Hip bone lost','red','!',4),('DIET + LIFTING','Hip bone lost','red','!',4)]),
  img('hip',6,7,[('Needs a bone plan','amb',6)]),clip('dl',7,8,[('Ask for a bone scan','grn',7)],.7),
  end(8,'BONES',[["Lose fat.",'ink'],["*Protect* bone.",'grn'],["Send this.",'ink']],'Send this.','BEAVERS ET AL. 2025 · '+NMA,tagcol='red')],
 "Weight loss after 60 and bone loss: in a 12-month trial, hip bone density dropped with dieting alone, and neither a weighted vest nor strength training prevented it.\nAre you losing weight right now?\nSource: Beavers et al., JAMA Network Open 2025 (INVEST RCT, n = 150, mean age 66, about 10 % weight loss). Talk to your doctor about a bone plan.\nSend this to someone on a diet after 60.\n#osteoathletic #bonehealth #weightloss #osteoporosis #over60",tagcol='red')

# 618 CHALLENGE (MYSTERY)
V('OA-618','mystery')
mk('OA-618','LONGEVITY_cancer','LONGEVITY  #1','A cancer trial where|*exercise* was the drug.','grn','COURNEYA ET AL. 2025 · NEJM',
 ["A cancer trial tested a new treatment. The treatment was exercise.","Same design as a drug trial. Same strict rules.","Eight hundred eighty-nine people who had finished chemo for colon cancer.","Half got a three-year coached exercise program. Half got health education booklets.","After about eight years: twenty-eight percent lower risk of cancer coming back, a new cancer, or death.","At five years, eighty percent were disease-free with exercise, versus seventy-four percent.","This was colon cancer after chemo. Talk to your oncologist before starting.","But the dose was simple: about forty-five to sixty minutes of brisk walking, three to four times a week.","Send this to someone who just finished cancer treatment."],
 [["A cancer trial where|*exercise* was the drug.","grn"],["Drug-trial|*rules*.","ice"],["*889* patients.","ice"],["Coached exercise|vs *booklets*.","ice"],["Risk:|*-28 %*.","grn"],["5 years:|*80 %* vs *74 %*.","grn"],["Colon cancer.|Ask your *oncologist*.","amb"],["Brisk walks,|*3-4×*/week.","grn"],None],
 [["CANCER","exercise","grn"],["DESIGN","phase 3","ice"],["RCT","n = 889","ice"],["PROGRAM","3 years","ice"],["DFS RISK","-28 %","grn"],["5-YR DFS","80 vs 74 %","grn"],["SCOPE","colon cancer","amb"],["DOSE","~10 MET-h/wk","grn"],None],
 [["ILLUSTRATION",""],None,["COURNEYA ET AL. 2025","NEJM · CHALLENGE TRIAL"],None,["HR 0.72",""],["DISEASE-FREE SURVIVAL",""],None,["AAFP SUMMARY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},{'walk':{'src':'v_carry.mp4'},'run':{'src':'v_run.mp4'}},
 [img('mito',0,2,[('Exercise as treatment','grn',0)]),paper(2,4,'N ENGL J MED · 2025','Structured exercise after adjuvant chemotherapy for colon cancer','COURNEYA ET AL. · CHALLENGE',{'to':889,'sub':['PATIENTS · 55 CENTERS'],'size':220}),
  {'type':'ring','from':4,'to':5,'pct':.28,'big':'-28 %','sub':['RECURRENCE, NEW CANCER','OR DEATH'],'col':'grn'},
  bars(5,7,'DISEASE-FREE AT 5 YEARS',[row('HEALTH EDUCATION',73.9,'gry',5,'# %',1),row('EXERCISE',80.3,'grn',5,'# %',1)],90,'COURNEYA ET AL. 2025'),
  clip('walk',7,8,[('Brisk walks · 3-4× a week','grn',7)],1),
  end(8,'LONGEVITY',[["Movement",'ink'],["*is* medicine.",'grn'],["Send this.",'ink']],'Send this.','COURNEYA ET AL. 2025 · '+NMA)],
 "Exercise after colon cancer: in a phase 3 trial, a 3-year coached exercise program cut the risk of recurrence, new cancer or death by 28 %.\nDo you know someone who just finished cancer treatment?\nSource: Courneya et al., NEJM 2025 (CHALLENGE RCT, n = 889, after chemotherapy for colon cancer). Talk to your oncologist before starting any program.\nSend this to someone who just finished cancer treatment.\n#osteoathletic #cancer #exercise #longevity #over50",tagcol='grn')

# 619 HART-D (VERSUS)
V('OA-619','versus')
mk('OA-619','METAB_diabetes','METABOLISM  #5','Diabetes: cardio|or *weights*?','ice','CHURCH ET AL. 2010 · JAMA',
 ["Type two diabetes. Should you lift weights or do cardio?","Make your bet. One of them, or the other.","Two hundred sixty-two inactive adults with type two diabetes. Nine months.","Weights only. Cardio only. Both combined. Or no exercise.","Weights alone and cardio alone did not significantly lower long-term blood sugar.","Only the combination did. And that group also cut back on diabetes medication more often.","So the winner wasn't one or the other. It was both.","This week: two strength sessions plus some brisk cardio. Check with your doctor first.","Send this to someone managing their blood sugar."],
 [["Diabetes: cardio|or *weights*?","ice"],["Make your *bet*.","amb"],["*262* adults,|9 months.","ice"],["Weights, cardio,|*both*, none.","ice"],["Alone:|*not significant*.","amb"],["Combined:|*HbA1c down*.","grn"],["Winner:|*both*.","grn"],["*2×* lift *+* cardio.","grn"],None],
 [["DIABETES","type 2","ice"],["QUIZ","bet","amb"],["RCT","n = 262","ice"],["ARMS","4","ice"],["SINGLE","n.s.","amb"],["COMBINED","HbA1c down","grn"],None,["TRY IT","both","grn"],None],
 [["ILLUSTRATION",""],None,["CHURCH ET AL. 2010","JAMA · HART-D"],None,["VS CONTROL",""],["HbA1c -0.34 %",""],None,["TALK TO YOUR DOCTOR",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'heart':rd('a_heart.png'),'kid':rd('a_kidneys.png')},{'dl':{'src':'v_deadlift.mp4'},'run':{'src':'v_run.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'thigh','label':'WEIGHTS','col':'ice','at':0},'right':{'img':'heart','label':'CARDIO','col':'ice','at':0}},
  paper(2,4,'JAMA · 2010','Effects of aerobic and resistance training on hemoglobin A1c levels in patients with type 2 diabetes','CHURCH ET AL. · HART-D',{'to':262,'sub':['ADULTS'],'size':220}),
  cards(4,7,[('WEIGHTS ONLY','Not significant','amb','~',4),('CARDIO ONLY','Not significant','amb','~',4),('BOTH','Blood sugar down','grn','✓',5)]),
  clip('dl',7,8,[('2× lift + cardio','grn',7)],.7),
  end(8,'METABOLISM',[["Lift *and*",'grn'],["move.",'ink'],["Send this.",'ink']],'Send this.','CHURCH ET AL. 2010 · '+NMA)],
 "Type 2 diabetes exercise: in the HART-D trial, only combined strength plus cardio training significantly lowered HbA1c; either alone did not.\nDo you do more cardio or more weights?\nSource: Church et al., JAMA 2010 (RCT, n = 262, 9 months). Talk to your doctor before changing your routine or medication.\nSend this to someone managing their blood sugar.\n#osteoathletic #diabetes #bloodsugar #strengthtraining #over50")

# 620 Ashar PRT (MYSTERY)
V('OA-620','mystery')
mk('OA-620','BACK_prt','BACK  #15','Back pain gone.|*No pills, no surgery*.','grn','ASHAR ET AL. 2022 · JAMA PSYCHIATRY',
 ["Two thirds of them ended up nearly pain-free. Without a pill or a scalpel.","So what was the treatment?","One hundred fifty-one adults with chronic back pain and no clear structural cause.","The treatment was four weeks of therapy that taught them their pain was a false alarm from the brain, not damage.","After treatment: sixty-six percent were pain-free or nearly. With a placebo injection: twenty percent.","Brain scans also changed in pain-processing areas.","The average age was forty-one, and pain was mild to moderate. But the lesson is big.","Hurt doesn't always mean harm. If scans are clear, ask about pain education.","Send this to someone who's tried everything for their back."],
 [["Back pain gone.|*No pills, no surgery*.","grn"],["The *treatment*?","amb"],["*151* adults,|chronic pain.","ice"],["Pain =|*false alarm*.","ice"],["*66 %* vs *20 %*|pain-free.","grn"],["Brain scans|*changed*.","ice"],["Avg age *41*.","amb"],["Hurt ≠ *harm*.","grn"],None],
 [["BACK PAIN","chronic","amb"],["THERAPY","PRT","amb"],["RCT","n = 151","ice"],["DOSE","4 weeks","ice"],["PAIN-FREE","66 vs 20 %","grn"],["fMRI","changed","ice"],["AGE","avg 41","amb"],["TRY IT","pain education","grn"],None],
 [["ILLUSTRATION",""],None,["ASHAR ET AL. 2022","JAMA PSYCHIATRY · RCT"],None,["VS PLACEBO INJECTION",""],None,["MILD TO MODERATE PAIN",""],["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'lumbar':rd('a_lumbar.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('lumbar',0,3,[('No pill · no scalpel','grn',0)]),img('brain',3,4,[('A false alarm','ice',3)]),
  bars(4,7,'PAIN-FREE OR NEARLY',[row('PLACEBO INJECTION',20,'gry',4,'# %'),row('PAIN REPROCESSING',66,'grn',4,'# %')],80,'ASHAR ET AL. 2022'),
  clip('walk',7,8,[('Hurt ≠ harm','grn',7)],.9),
  end(8,'BACK',[["Hurt",'ink'],["≠ *harm*.",'grn'],["Send this.",'ink']],'Send this.','ASHAR ET AL. 2022 · '+NMA)],
 "Chronic back pain without pills: after 4 weeks of pain reprocessing therapy, 66 % were pain-free or nearly, vs 20 % with a placebo injection.\nHas a scan ever explained your back pain?\nSource: Ashar et al., JAMA Psychiatry 2022 (RCT, n = 151, mean age 41, mild to moderate pain without clear structural cause).\nSend this to someone who's tried everything for their back.\n#osteoathletic #backpain #chronicpain #painscience #lowbackpain",tagcol='grn')

# 621 PFMT (SCENE)
V('OA-621','scene')
mk('OA-621','PELVIC_floor','PELVIC FLOOR  #1','Leak when you sneeze?|*Train it*.','grn','DUMOULIN ET AL. 2018 · COCHRANE',
 ["You sneeze. You laugh. You jump. And a little leaks.","Most women think it's just part of aging. But it's a muscle problem.","A Cochrane review pooled thirty-one trials with almost two thousand women.","Women with stress leakage did pelvic floor muscle training, or nothing.","With training, they were about eight times more likely to report being cured. Fifty-six percent, versus six.","Trials were small to medium, and most ran under a year. Still, this is first-line advice.","Therefore, pads are not the plan. Training is.","Today: squeeze and lift for ten seconds, relax ten. Ten times. Ideally with a pelvic floor physio.","Send this to a woman who's stopped jumping."],
 [["Leak when you sneeze?|*Train it*.","grn"],["A *muscle*|problem.","amb"],["*31* trials,|~1,800 women.","ice"],["Training vs|*nothing*.","ice"],["Cured:|*56 %* vs *6 %*.","grn"],["Mostly *short*|trials.","amb"],["Pads aren't|the *plan*.","grn"],["*10 × 10 s*.","grn"],None],
 [["PELVIC FLOOR","leakage","amb"],["CAUSE","muscle","amb"],["COCHRANE","31 RCTs","ice"],["COMPARE","PFMT vs none","ice"],["CURED","56 vs 6 %","grn"],["FOLLOW-UP","< 1 year","amb"],None,["TRY IT","10×10 s","grn"],None],
 [["ILLUSTRATION",""],None,["DUMOULIN ET AL. 2018","COCHRANE REVIEW"],None,["STRESS INCONTINENCE · RR 8.38",""],None,None,["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png'),'sling':rd('a_oblique_sling.png')},{'jump':{'src':'v_jump.mp4'}},
 [clip('jump',0,2,[('Sneeze · laugh · jump','amb',0)],.8),paper(2,4,'COCHRANE REVIEW · 2018','Pelvic floor muscle training versus no treatment, or inactive control treatments, for urinary incontinence in women','DUMOULIN ET AL.',{'to':31,'sub':['TRIALS'],'size':220}),
  bars(4,6,'REPORTED CURE · STRESS LEAKAGE',[row('NO TRAINING',6,'gry',4,'# %'),row('FLOOR TRAINING',56,'grn',4,'# %')],70,'DUMOULIN ET AL. 2018 · ~8×'),
  img('hip',6,7,[('Training, not pads','grn',6)]),img('sling',7,8,[('10 × 10 seconds','grn',7)]),
  end(8,'PELVIC FLOOR',[["Train",'ink'],["it *too*.",'grn'],["Send this.",'ink']],'Send this.','DUMOULIN ET AL. 2018 · '+NMA)],
 "Leaking when you sneeze or jump: in a Cochrane review, women with stress incontinence who did pelvic floor muscle training were about 8 times more likely to report a cure (56 % vs 6 %).\nHave you ever been shown how to train your pelvic floor?\nSource: Dumoulin et al., Cochrane 2018 (31 trials, 1,817 women). Mostly short follow-up. A pelvic floor physio can guide you.\nSend this to a woman who's stopped jumping.\n#osteoathletic #pelvicfloor #womenshealth #incontinence #over40",tagcol='grn')

# 622 Kovacs mattress (MYTH)
V('OA-622','myth')
mk('OA-622','MC21_mattress','MYTH CHECK  #21','Bad back?|Get a *firm mattress*?','red','KOVACS ET AL. 2003 · LANCET',
 ["Bad back? Sleep on something hard. That's what doctors told people for decades.","But was it ever tested? Yes. In a real trial.","Three hundred thirteen adults with chronic low back pain that hurt in bed and on rising.","Half got a firm mattress. Half got a medium-firm one. Nobody knew which.","After ninety days, the medium-firm group did better for pain in bed and for disability.","One trial, and firmness scales vary by brand. But the old advice didn't win.","Verdict on firm is best: wrong.","Choose medium-firm. Then get up and move in the morning.","Send this to someone who sleeps on a board."],
 [["Bad back?|Get a *firm mattress*?","red"],["Was it *tested*?","amb"],["*313*|adults.","ice"],["Firm vs|*medium-firm*.","ice"],["Medium-firm:|*better*.","grn"],["*One* trial.","amb"],["Verdict:|*wrong*.","red"],["*Medium-firm*.|Then move.","grn"],None],
 [["MATTRESS","back pain","red"],["CLAIM","firm best","red"],["RCT","n = 313","ice"],["BLINDING","double","ice"],["MEDIUM-FIRM","better","grn"],["EVIDENCE","one trial","amb"],["VERDICT","wrong","red"],["TRY IT","medium-firm","grn"],None],
 [["ILLUSTRATION",""],None,["KOVACS ET AL. 2003","LANCET · RCT"],None,["PAIN IN BED · DISABILITY",""],None,["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'spine':rd('a_spine_full.png')},{'ss':{'src':'v_sitstand.mp4'}},
 [img('spine',0,2,[('Sleep on a board?','red',0)]),paper(2,4,'THE LANCET · 2003','Effect of firmness of mattress on chronic non-specific low-back pain','KOVACS ET AL.',{'to':313,'sub':['ADULTS'],'size':220}),
  {'type':'compare','from':4,'to':7,'left':{'img':'lumbar','label':'FIRM','col':'gry','at':4},'right':{'img':'lumbar','label':'MEDIUM-FIRM','col':'grn','at':4},'stamps':[stp(4.5,'BETTER','MEDIUM-FIRM','grn',780,1000),stp(6,'WRONG','FIRM IS BEST','red',540,1420)]},
  clip('ss',7,8,[('Medium-firm · then move','grn',7)],1),
  end(8,'MYTH CHECK',[["Not too",'ink'],["*hard*.",'grn'],["Send this.",'ink']],'Send this.','KOVACS ET AL. 2003 · '+NMA,tagcol='red')],
 "Best mattress for back pain: in a double-blind trial, medium-firm mattresses beat firm ones for pain in bed and disability after 90 days.\nIs your mattress firm, medium or soft?\nSource: Kovacs et al., The Lancet 2003 (RCT, n = 313, chronic low back pain). One trial; firmness ratings vary by brand.\nSend this to someone who sleeps on a board.\n#osteoathletic #backpain #mattress #sleep #lowbackpain",tagcol='red')

# 623 Pereira hyaluronic (MYTH)
V('OA-623','myth')
mk('OA-623','MC22_gelshot','MYTH CHECK  #22','Gel shots for|*knee arthritis*?','red','PEREIRA ET AL. 2022 · BMJ',
 ["Gel injections for knee arthritis. They're called lubricant shots. Do they work?","The claim: they oil the joint and ease the pain.","Researchers pooled one hundred sixty-nine trials with over twenty-one thousand patients.","In the biggest, best trials, the shots cut pain by about two points on a hundred-point scale versus placebo.","That's too small for anyone to feel. And serious side effects were about fifty percent more common.","Results vary by product, and some people feel better. But not more than placebo.","Verdict: mostly a myth.","Ask about exercise therapy and weight management first. They have stronger evidence.","Send this to someone booked for a knee injection."],
 [["Gel shots for|*knee arthritis*?","red"],["Claim: they|*oil* the joint.","amb"],["*169* trials,|21,000+ people.","ice"],["Pain:|*-2* of *100*.","amb"],["Serious side effects:|*~1.5×*.","red"],["Some feel better.|Placebo too.","amb"],["Verdict:|*mostly myth*.","red"],["Exercise *first*.","grn"],None],
 [["KNEE OA","gel shots","red"],["CLAIM","lubricant","amb"],["META","169 trials","ice"],["PAIN","-2 mm","amb"],["SAE","RR 1.49","red"],None,["VERDICT","mostly myth","red"],["TRY IT","exercise","grn"],None],
 [["ILLUSTRATION",""],None,["PEREIRA ET AL. 2022","BMJ · META-ANALYSIS"],["VS PLACEBO · 100 MM SCALE",""],["SERIOUS ADVERSE EVENTS",""],None,["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png')},{'sq':{'src':'v_squat.mp4'}},
 [img('knee',0,2,[('Oil for the joint?','red',0)]),paper(2,3,'THE BMJ · 2022','Viscosupplementation for knee osteoarthritis: systematic review and meta-analysis','PEREIRA ET AL.',{'to':169,'sub':['TRIALS · 21,163 PATIENTS'],'size':220}),
  cards(3,7,[('PAIN VS PLACEBO','-2 on a 100 scale','amb','~',3),('SERIOUS SIDE EFFECTS','About 1.5× more','red','!',4),('VERDICT','Mostly myth','red','✗',6)]),
  clip('sq',7,8,[('Exercise first','grn',7)],.6),
  end(8,'MYTH CHECK',[["Ask what",'ink'],["it *adds*.",'amb'],["Send this.",'ink']],'Send this.','PEREIRA ET AL. 2022 · '+NMA,tagcol='red')],
 "Hyaluronic acid (gel) injections for knee arthritis: across 169 trials, the pain benefit vs placebo was about 2 points on a 100-point scale, with more serious adverse events.\nHave you been offered a gel shot for your knee?\nSource: Pereira et al., BMJ 2022 (meta-analysis, 169 trials, n = 21,163). Talk to your doctor about all options.\nSend this to someone booked for a knee injection.\n#osteoathletic #kneepain #osteoarthritis #injections #over50",tagcol='red')

# 624 RESTORE PRP (VERSUS)
V('OA-624','versus')
mk('OA-624','KNEE_prp','KNEE  #8','PRP vs salt water|for *knee arthritis*.','amb','BENNELL ET AL. 2021 · JAMA',
 ["Your own blood, spun and injected into your knee. Or plain salt water. Which helps more?","Place your bet. Most clinics would bet on the blood.","Two hundred eighty-eight adults over fifty with knee arthritis. Three weekly shots.","Half got platelet-rich plasma. Half got saline. Nobody knew which.","After a year: knee pain dropped two point one points with PRP. One point eight with salt water.","No real difference. And no difference in cartilage on MRI either.","So the winner? Neither. The shot itself seems to do most of the work.","Before paying for PRP, ask what it adds over exercise therapy.","Send this to someone considering PRP."],
 [["PRP vs salt water|for *knee arthritis*.","amb"],["Place your *bet*.","amb"],["*288* adults,|50+.","ice"],["PRP vs|*saline*.","ice"],["Pain: *-2.1*|vs *-1.8*.","amb"],["Cartilage:|*no difference*.","amb"],["Winner:|*neither*.","red"],["Ask what|it *adds*.","grn"],None],
 [["KNEE OA","PRP","amb"],["QUIZ","bet","amb"],["RCT","n = 288","ice"],["BLINDING","triple","ice"],["PAIN 12 MO","-2.1 vs -1.8","amb"],["MRI","no change","amb"],None,["TRY IT","ask","grn"],None],
 [["ILLUSTRATION",""],None,["BENNELL ET AL. 2021","JAMA · RESTORE"],None,["0-10 SCALE",""],["TIBIAL CARTILAGE VOLUME",""],None,["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png')},{'step':{'src':'v_stepup.mp4'}},
 [{'type':'compare','from':0,'to':4,'left':{'img':'knee','label':'PRP','col':'ice','at':0},'right':{'img':'knee','label':'SALINE','col':'gry','at':0}},
  bars(4,7,'KNEE PAIN CHANGE · 12 MONTHS',[row('PRP',2.1,'amb',4,'-#',1),row('SALINE',1.8,'gry',4,'-#',1)],3,'BENNELL ET AL. 2021 · 0-10 SCALE',stamps=[stp(5.5,'TIE','NO REAL DIFFERENCE','amb',780,1300)]),
  clip('step',7,8,[('Ask what it adds','grn',7)],.8),
  end(8,'KNEE',[["Save",'ink'],["your *money*?",'amb'],["Send this.",'ink']],'Send this.','BENNELL ET AL. 2021 · '+NMA)],
 "PRP injections for knee arthritis: in a 288-person blinded trial, platelet-rich plasma was no better than saline for pain or cartilage at 12 months.\nWould you pay for PRP?\nSource: Bennell et al., JAMA 2021 (RESTORE RCT, n = 288, age 50+, mild to moderate knee OA). Talk to your doctor about all options.\nSend this to someone considering PRP.\n#osteoathletic #kneepain #osteoarthritis #prp #over50",tagcol='amb')

# 625 Epley (SCENE)
V('OA-625','scene')
mk('OA-625','BALANCE_epley','BALANCE  #1','The room spins when|you *roll over*?','grn','HILTON & PINDER 2014 · COCHRANE',
 ["Rolling over in bed, and the whole room spins for thirty seconds.","That's often a common inner ear problem. Tiny crystals in the wrong canal.","And there's a simple head maneuver for it. It's called the Epley.","A Cochrane review compared it with a fake maneuver or no treatment. Five trials, two hundred seventy-three people.","Vertigo fully went away in fifty-six percent with Epley, versus twenty-one percent without.","It's short-term evidence, and it needs the right diagnosis first.","Therefore, don't just wait it out for months.","If rolling over makes the room spin, ask a doctor or vestibular physio to test you.","Send this to someone who gets dizzy in bed."],
 [["The room spins when|you *roll over*?","grn"],["*Crystals* in|the wrong place.","ice"],["The *Epley*.","grn"],["vs *fake*|maneuver.","ice"],["Resolved:|*56 %* vs *21 %*.","grn"],["Needs the right|*diagnosis*.","amb"],["Don't just|*wait*.","amb"],["Ask to be|*tested*.","grn"],None],
 [["VERTIGO","BPPV","ice"],["CAUSE","crystals","ice"],["TREATMENT","Epley","grn"],["COCHRANE","5 RCTs","ice"],["RESOLVED","56 vs 21 %","grn"],["EVIDENCE","short-term","amb"],None,["TRY IT","get tested","grn"],None],
 [["ILLUSTRATION",""],["ONE COMMON CAUSE",""],None,["HILTON & PINDER 2014","COCHRANE REVIEW"],["OR 4.42",""],None,None,["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'cerv':rd('a_cervical.png')},{},
 [img('cerv',0,2,[('Room spins','amb',0)]),img('brain',2,3,[('Head maneuver','grn',2)]),paper(3,4,'COCHRANE REVIEW · 2014','The Epley (canalith repositioning) manoeuvre for benign paroxysmal positional vertigo','HILTON & PINDER',{'to':273,'sub':['PEOPLE · 5 TRIALS'],'size':220}),
  bars(4,6,'VERTIGO FULLY RESOLVED',[row('SHAM OR NONE',21,'gry',4,'# %'),row('EPLEY',56,'grn',4,'# %')],70,'HILTON & PINDER 2014'),
  img('cerv',6,8,[('Ask to be tested','grn',7)]),
  end(8,'BALANCE',[["Spinning?",'ink'],["Get *tested*.",'grn'],["Send this.",'ink']],'Send this.','HILTON & PINDER 2014 · '+NMA)],
 "Vertigo when you roll over in bed (BPPV): in a Cochrane review, the Epley maneuver fully resolved vertigo in 56 % vs 21 % with a sham or no treatment.\nHave you ever had the room spin when you lie down?\nSource: Hilton & Pinder, Cochrane 2014 (5 trials, 273 people). Needs a proper diagnosis by a doctor or vestibular physio first.\nSend this to someone who gets dizzy in bed.\n#osteoathletic #vertigo #dizziness #balance #over50",tagcol='grn')

# 626 BFR (MYSTERY)
V('OA-626','mystery')
mk('OA-626','MUSCLE_bfr','MUSCLE  #14','Light weights,|*heavy results*?','ice','CENTNER ET AL. 2019 · SPORTS MED',
 ["Light weights only. Yet their muscles grew like they'd lifted heavy.","The trick sits around their upper arm or thigh.","It's called blood flow restriction. A cuff slows blood leaving the muscle during light sets.","Researchers pooled eleven studies in older adults. Two hundred thirty-eight people.","Light weights with the cuff built about as much muscle as heavy training.","But strength went up less than with heavy weights.","And it needs proper cuffs and guidance, especially with heart or vessel issues.","Can't lift heavy because of your joints? Ask a trained physio about blood flow restriction.","Send this to someone who can't lift heavy anymore."],
 [["Light weights,|*heavy results*?","ice"],["The *trick*.","amb"],["A *cuff*|slows blood.","ice"],["*11* studies,|older adults.","ice"],["Muscle:|*similar*.","grn"],["Strength:|*less*.","amb"],["Needs *guidance*.","red"],["Ask a|*trained physio*.","grn"],None],
 [["BFR","light load","ice"],["HOW","cuff","ice"],["MECHANISM","restricted flow","ice"],["META","n = 238","ice"],["MUSCLE","≈ heavy","grn"],["STRENGTH","< heavy","amb"],["SAFETY","supervised","red"],["TRY IT","physio","grn"],None],
 [["ILLUSTRATION",""],None,["ONE POSSIBLE REASON",""],["CENTNER ET AL. 2019","SPORTS MED · META"],["VS HIGH-LOAD TRAINING",""],None,None,["TALK TO YOUR DOCTOR",NMA]],
 {'thigh':rd('a_thigh_xs.png'),'fiber':rd('a_fiber.png')},{'carry':{'src':'v_carry.mp4'}},
 [img('fiber',0,2,[('Light weight · big growth','ice',0)]),img('thigh',2,3,[('A cuff on the limb','ice',2)]),paper(3,4,'SPORTS MEDICINE · 2019','Effects of blood flow restriction training on muscular strength and hypertrophy in older individuals','CENTNER ET AL.',{'to':238,'sub':['OLDER ADULTS'],'size':220}),
  cards(4,7,[('MUSCLE GROWTH','Similar to heavy','grn','≈',4),('STRENGTH','Less than heavy','amb','~',5),('SAFETY','Guidance needed','red','!',6)]),
  clip('carry',7,8,[('Ask a trained physio','grn',7)],.8),
  end(8,'MUSCLE',[["Light",'ink'],["can *work*.",'grn'],["Send this.",'ink']],'Send this.','CENTNER ET AL. 2019 · '+NMA)],
 "Blood flow restriction training for older adults: light weights with a cuff built about as much muscle as heavy training in a meta-analysis, though strength gains were smaller.\nHave you heard of BFR training?\nSource: Centner et al., Sports Medicine 2019 (meta-analysis, 11 studies, n = 238). Use proper cuffs with trained guidance; talk to your doctor if you have heart or vessel issues.\nSend this to someone who can't lift heavy anymore.\n#osteoathletic #bfrtraining #musclegain #strengthtraining #over60")

# 627 Saint-Maurice (SCENE)
V('OA-627','scene')
mk('OA-627','LONGEVITY_late','LONGEVITY  #2','Never exercised|before *40*?','grn','SAINT-MAURICE ET AL. 2019 · JAMA NETW OPEN',
 ["Skipped sports as a kid? Barely moved in your twenties? Is it too late?","That's the exact question researchers asked over three hundred thousand Americans.","They mapped how active people were from their teens to their early sixties.","Some were inactive young, but started moving in their forties and fifties.","That group had a thirty-two to thirty-five percent lower risk of death. Similar to people active their whole lives.","It's observational, based on memory of past activity. A link, not proof.","But the message is clear: the late starters weren't too late.","Start this week. Even a few hours of activity a week counts.","Send this to someone who thinks they started too late."],
 [["Never exercised|before *40*?","grn"],["*300,000+*|Americans.","ice"],["Teens to|*early 60s*.","ice"],["Late *starters*.","ice"],["Risk:|*-32 to -35 %*.","grn"],["*Link*, not proof.","amb"],["Not *too late*.","grn"],["Start *this week*.","grn"],None],
 [["LATE START","40+","grn"],["COHORT","315,000+","ice"],["SPAN","15 to 61","ice"],["GROUP","increasers","ice"],["MORTALITY","-32 to -35 %","grn"],["TYPE","observational","amb"],None,["TRY IT","start","grn"],None],
 [["ILLUSTRATION",""],["SAINT-MAURICE ET AL. 2019","JAMA NETW OPEN"],None,None,["VS ALWAYS INACTIVE",""],["SELF-REPORTED",""],None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},{'walk':{'src':'v_carry.mp4'},'run':{'src':'v_run.mp4'}},
 [clip('walk',0,1,[('Too late?','amb',0)],.9),paper(1,4,'JAMA NETWORK OPEN · 2019','Association of leisure-time physical activity across the adult life course with all-cause and cause-specific mortality','SAINT-MAURICE ET AL.',{'to':315000,'sub':['ADULTS'],'size':180}),
  {'type':'ring','from':4,'to':6,'pct':.35,'big':'-35 %','sub':['RISK OF DEATH','STARTED IN MIDLIFE'],'col':'grn'},
  img('mito',6,7,[('Not too late','grn',6)]),clip('run',7,8,[('Start this week','grn',7)],.7),
  end(8,'LONGEVITY',[["Start",'ink'],["*now*.",'grn'],["Send this.",'ink']],'Send this.','SAINT-MAURICE ET AL. 2019 · '+NMA)],
 "Starting exercise after 40: adults who were inactive young but became active in midlife had a 32-35 % lower risk of death, similar to people active all their lives.\nWhen did you start exercising?\nSource: Saint-Maurice et al., JAMA Network Open 2019 (cohort, 315,000+ adults). Observational and self-reported: linked, not proof.\nSend this to someone who thinks they started too late.\n#osteoathletic #longevity #exercise #nevertoolate #over40",tagcol='grn')

# 628 Carvalho open-label placebo (MYSTERY)
V('OA-628','mystery')
mk('OA-628','BACK_olp','BACK  #16','They *knew* it was|a sugar pill. It *still* worked.','amb','CARVALHO ET AL. 2016 · PAIN',
 ["No drug in the pill, and they were told so. Their back pain dropped anyway.","How is that even possible?","Ninety-seven adults with chronic low back pain kept their usual treatment.","Half also took a placebo pill twice a day for three weeks. And they were told it was a placebo.","Their pain dropped by one point five points out of ten. The usual-care group barely changed.","Disability improved too. One small study, and the patients weren't blinded.","One possible reason: expectation and ritual can turn down pain signals.","It shows how much your brain shapes pain. Use that: positive routines, movement, belief you'll recover.","Send this to someone who thinks pain is all in the tissue."],
 [["They *knew* it was|a sugar pill. It *still* worked.","amb"],["*How*?","amb"],["*97* adults,|back pain.","ice"],["Placebo, *openly*.","ice"],["Pain:|*-1.5* vs ~0.","grn"],["*Small* study.","amb"],["*Expectation*|matters.","ice"],["Use your|*brain*.","grn"],None],
 [["PLACEBO","open label","amb"],["QUESTION","how?","amb"],["RCT","n = 97","ice"],["DOSE","2×/day, 3 wk","ice"],["PAIN","-1.5 vs 0.2","grn"],["EVIDENCE","small","amb"],["ONE REASON","expectation","ice"],["TRY IT","routines","grn"],None],
 [["ILLUSTRATION",""],None,["CARVALHO ET AL. 2016","PAIN · RCT"],None,["0-10 SCALE",""],["NOT BLINDED",""],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'cr':rd('a_creatine.png'),'lumbar':rd('a_lumbar.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('cr',0,2,[('No drug inside','amb',0)]),paper(2,4,'PAIN · 2016','Open-label placebo treatment in chronic low back pain: a randomized controlled trial','CARVALHO ET AL.',{'to':97,'sub':['ADULTS'],'size':220}),
  bars(4,6,'PAIN DROP · 3 WEEKS (0-10)',[row('USUAL CARE',0.2,'gry',4,'-#',1),row('+ OPEN PLACEBO',1.5,'grn',4,'-#',1)],2,'CARVALHO ET AL. 2016'),
  img('brain',6,7,[('Expectation matters','ice',6)]),clip('walk',7,8,[('Routines · movement','grn',7)],.9),
  end(8,'BACK',[["Your brain",'ink'],["*shapes* pain.",'grn'],["Send this.",'ink']],'Send this.','CARVALHO ET AL. 2016 · '+NMA)],
 "Open-label placebo for back pain: people who knew they were taking a sugar pill still reported less pain (-1.5 vs -0.2 on a 0-10 scale) after 3 weeks.\nDoes this surprise you?\nSource: Carvalho et al., Pain 2016 (RCT, n = 97, chronic low back pain). Small, unblinded study.\nSend this to someone who thinks pain is all in the tissue.\n#osteoathletic #backpain #placebo #painscience #chronicpain",tagcol='amb')

# 629 Rubinstein SMT (VERSUS)
V('OA-629','versus')
mk('OA-629','BACK_manip','BACK  #17','Spinal manipulation|vs *exercise*.','ice','RUBINSTEIN ET AL. 2019 · BMJ',
 ["Chiropractic crack, or exercise at home. Which helps chronic back pain more?","Pick your side.","Researchers pooled forty-seven trials. Over nine thousand people with chronic low back pain.","Spinal manipulation was compared with exercise, medication and other recommended care.","The result: about the same. Similar pain relief at one, six and twelve months.","A small short-term boost in function, which faded by six months.","So the winner is whichever you'll stick with. Many do best combining hands-on care with exercise.","If manipulation helps you move, use it as a door opener. Then keep moving.","Send this to someone who sees a chiropractor every week."],
 [["Spinal manipulation|vs *exercise*.","ice"],["Pick your *side*.","amb"],["*47* trials,|*9,000+* people.","ice"],["vs recommended|*care*.","ice"],["Pain:|*about the same*.","amb"],["Function boost|*fades*.","amb"],["Winner: what you|*stick with*.","grn"],["Door opener.|Then *move*.","grn"],None],
 [["MANIPULATION","back pain","ice"],["QUIZ","pick","amb"],["META","47 RCTs","ice"],["COMPARE","recommended","ice"],["PAIN","similar","amb"],["FUNCTION","short-term","amb"],None,["TRY IT","move","grn"],None],
 [["ILLUSTRATION",""],None,["RUBINSTEIN ET AL. 2019","BMJ · META"],None,["1, 6, 12 MONTHS",""],None,None,["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'spine':rd('a_spine_full.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'spine','label':'MANIPULATION','col':'ice','at':0},'right':{'img':'lumbar','label':'EXERCISE','col':'ice','at':0}},
  paper(2,4,'THE BMJ · 2019','Benefits and harms of spinal manipulative therapy for the treatment of chronic low back pain','RUBINSTEIN ET AL.',{'to':47,'sub':['TRIALS · 9,211 PEOPLE'],'size':220}),
  {'type':'compare','from':4,'to':6,'left':{'img':'spine','label':'MANIPULATION','col':'ice','at':4},'right':{'img':'lumbar','label':'RECOMMENDED CARE','col':'ice','at':4},'stamps':[stp(4.4,'SAME','PAIN · 1-12 MONTHS','amb',540,1000)]},
  clip('dl',6,8,[('Door opener · then move','grn',7)],.7),
  end(8,'BACK',[["Keep",'ink'],["*moving*.",'grn'],["Send this.",'ink']],'Send this.','RUBINSTEIN ET AL. 2019 · '+NMA)],
 "Spinal manipulation for chronic low back pain: across 47 trials, it gave similar pain relief to exercise and other recommended care at 1, 6 and 12 months.\nHave you tried manipulation, exercise, or both?\nSource: Rubinstein et al., BMJ 2019 (meta-analysis, 47 RCTs, n = 9,211). Small short-term function benefit only.\nSend this to someone who sees a chiropractor every week.\n#osteoathletic #backpain #chiropractic #physiotherapy #lowbackpain")

# 630 Davis massage (MYTH)
V('OA-630','myth')
mk('OA-630','MC23_massage','MYTH CHECK  #23','Sports massage makes|you *perform better*?','amb','DAVIS ET AL. 2020 · BMJ OPEN SEM',
 ["Massage before a race. Massage after a game. It boosts performance. Right?","Let's put that claim on trial.","Researchers pooled twenty-nine studies with over one thousand people.","They checked strength, jumping, sprinting, endurance and fatigue.","Performance: no improvement. Not one measure.","But massage did slightly reduce muscle soreness and improve flexibility a little.","Verdict: half true. It feels good, it eases soreness, but it won't make you faster.","Enjoy a massage for recovery. Don't count on it for performance.","Send this to someone who books a massage before every race."],
 [["Sports massage makes|you *perform better*?","amb"],["On *trial*.","amb"],["*29* studies,|1,000+ people.","ice"],["Strength, sprint,|*endurance*.","ice"],["Performance:|*no change*.","red"],["Soreness:|*slightly less*.","grn"],["Verdict:|*half true*.","amb"],["For *recovery*,|not speed.","grn"],None],
 [["MASSAGE","sport","amb"],["CLAIM","performance","amb"],["META","29 studies","ice"],["OUTCOMES","7","ice"],["PERFORMANCE","none","red"],["DOMS","small benefit","grn"],["VERDICT","half true","amb"],["TRY IT","recovery","grn"],None],
 [["ILLUSTRATION",""],None,["DAVIS ET AL. 2020","BMJ OPEN SEM · META"],None,None,["FLEXIBILITY + DOMS",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'thigh':rd('a_thigh_xs2.png'),'fiber':rd('a_fiber.png')},{'run':{'src':'v_run.mp4'}},
 [img('thigh',0,2,[('Faster after massage?','amb',0)]),paper(2,4,'BMJ OPEN SPORT & EXERCISE MED · 2020','Effect of sports massage on performance and recovery: a systematic review and meta-analysis','DAVIS ET AL.',{'to':29,'sub':['STUDIES · 1,012 PEOPLE'],'size':220}),
  cards(4,7,[('PERFORMANCE','No improvement','red','✗',4),('SORENESS','Slightly less','grn','✓',5),('VERDICT','Half true','amb','~',6)]),
  clip('run',7,8,[('For recovery, not speed','grn',7)],.7),
  end(8,'MYTH CHECK',[["Feels good.",'ink'],["Not *faster*.",'amb'],["Send this.",'ink']],'Send this.','DAVIS ET AL. 2020 · '+NMA,tagcol='amb')],
 "Does sports massage improve performance? A meta-analysis of 29 studies found no improvement in strength, sprint, jump, endurance or fatigue, but small benefits for soreness and flexibility.\nDo you get massages for recovery?\nSource: Davis et al., BMJ Open Sport & Exercise Medicine 2020 (meta-analysis, 29 studies, n = 1,012).\nSend this to someone who books a massage before every race.\n#osteoathletic #massage #recovery #sportsscience #mythbusting",tagcol='amb')

# 631 Fransen hip OA (SCENE)
V('OA-631','scene')
mk('OA-631','HIP_oa','HIP  #1','Hip arthritis?|*Exercise* is treatment.','grn','FRANSEN ET AL. 2014 · COCHRANE',
 ["Putting on your socks hurts. Getting out of the car hurts. It's your hip.","The usual instinct is to rest it. But rest can let the muscles around the hip fade.","A Cochrane review pooled ten trials of exercise for hip arthritis.","People did strengthening, functional training or aerobic work, supervised or in groups.","Pain dropped from about twenty-nine to twenty-one on a hundred-point scale. Function improved too.","Quality of life didn't change much, and nobody could be blinded to exercise.","Therefore, exercise is a first-line treatment, not something to wait on.","Today: ten sit-to-stands from a chair, slow and controlled. Add side-lying leg lifts.","Send this to someone with a sore hip."],
 [["Hip arthritis?|*Exercise* is treatment.","grn"],["Rest lets|muscle *fade*.","amb"],["*10* trials.","ice"],["Strength,|*function*.","ice"],["Pain:|*29 → 21*.","grn"],["Quality of life:|*no change*.","amb"],["*First-line*.","grn"],["*10* sit-to-stands.","grn"],None],
 [["HIP OA","exercise","grn"],["REST","muscle loss","amb"],["COCHRANE","10 RCTs","ice"],["TYPE","land-based","ice"],["PAIN","29 → 21","grn"],["QoL","no change","amb"],None,["TRY IT","sit-to-stand","grn"],None],
 [["ILLUSTRATION",""],["ONE POSSIBLE REASON",""],["FRANSEN ET AL. 2014","COCHRANE REVIEW"],None,["0-100 SCALE · HIGH QUALITY",""],None,None,["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png')},{'ss':{'src':'v_sitstand.mp4'}},
 [img('hip',0,2,[('Socks hurt','amb',0)]),paper(2,4,'COCHRANE REVIEW · 2014','Exercise for osteoarthritis of the hip','FRANSEN ET AL.',{'to':10,'sub':['TRIALS'],'size':220}),
  bars(4,6,'HIP PAIN (0-100)',[row('NO EXERCISE',29,'gry',4,'#'),row('EXERCISE',21,'grn',4,'#')],35,'FRANSEN ET AL. 2014'),
  img('hip',6,7,[('First-line','grn',6)]),clip('ss',7,8,[('10 slow sit-to-stands','grn',7)],1),
  end(8,'HIP',[["Move",'ink'],["the *hip*.",'grn'],["Send this.",'ink']],'Send this.','FRANSEN ET AL. 2014 · '+NMA)],
 "Hip arthritis and exercise: in a Cochrane review of 10 trials, exercise lowered hip pain from about 29 to 21 on a 100-point scale and improved function.\nWhat hurts most with your hip: socks, stairs or the car?\nSource: Fransen et al., Cochrane 2014 (10 RCTs, high-quality evidence for pain). Quality of life did not change much.\nSend this to someone with a sore hip.\n#osteoathletic #hippain #osteoarthritis #exercise #over50",tagcol='grn')

# 632 Shrestha standing desk (MYTH)
V('OA-632','myth')
mk('OA-632','MC24_desk','MYTH CHECK  #24','Standing desk:|*healthier*?','amb','SHRESTHA ET AL. 2018 · COCHRANE',
 ["New standing desk. You feel healthier already. But are you?","Let's test the claim that standing desks fix sitting.","A Cochrane review looked at thirty-four studies with about three thousand four hundred workers.","With sit-stand desks, people sat about one hundred minutes less per workday, in the first months.","After a few months, that dropped to about an hour less.","And the evidence was low quality. Health benefits remain unproven.","Verdict: half true. Less sitting, yes. Proven health gains, not yet.","Use the desk to break up sitting. But add real movement: walk breaks, stairs, strength.","Send this to someone who thinks standing counts as exercise."],
 [["Standing desk:|*healthier*?","amb"],["On *trial*.","amb"],["*34* studies,|~3,400 workers.","ice"],["Sitting:|*-100 min*/day.","grn"],["Later:|*1 hour less*.","amb"],["Health gains:|*unproven*.","red"],["Verdict:|*half true*.","amb"],["Add real|*movement*.","grn"],None],
 [["DESK","sit-stand","amb"],["CLAIM","healthier","amb"],["COCHRANE","34 studies","ice"],["SHORT-TERM","-100 min","grn"],["MEDIUM-TERM","-57 min","amb"],["HEALTH","unproven","red"],["VERDICT","half true","amb"],["TRY IT","move","grn"],None],
 [["ILLUSTRATION",""],None,["SHRESTHA ET AL. 2018","COCHRANE REVIEW"],["UP TO 3 MONTHS",""],["3-12 MONTHS",""],["LOW-QUALITY EVIDENCE",""],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'spine':rd('a_spine_full.png'),'lumbar':rd('a_lumbar.png')},{'walk':{'src':'v_carry.mp4'},'step':{'src':'v_stepup.mp4'}},
 [img('spine',0,2,[('Healthier already?','amb',0)]),paper(2,3,'COCHRANE REVIEW · 2018','Workplace interventions for reducing sitting at work','SHRESTHA ET AL.',{'to':34,'sub':['STUDIES'],'size':220}),
  bars(3,5,'LESS SITTING AT WORK · PER DAY',[row('FIRST 3 MONTHS',100,'grn',3,'-# min'),row('3-12 MONTHS',57,'amb',4,'-# min')],120,'SHRESTHA ET AL. 2018 · LOW QUALITY'),
  cards(5,7,[('HEALTH BENEFITS','Unproven','red','✗',5),('VERDICT','Half true','amb','~',6)]),
  clip('step',7,8,[('Add real movement','grn',7)],.8),
  end(8,'MYTH CHECK',[["Standing",'ink'],["≠ *exercise*.",'amb'],["Send this.",'ink']],'Send this.','SHRESTHA ET AL. 2018 · '+NMA,tagcol='amb')],
 "Standing desks and health: sit-stand desks cut sitting at work by about 100 minutes a day at first and about an hour later, but health benefits are still unproven.\nDo you use a standing desk?\nSource: Shrestha et al., Cochrane 2018 (34 studies, n = 3,397). Low-quality evidence.\nSend this to someone who thinks standing counts as exercise.\n#osteoathletic #standingdesk #sitting #deskjob #mythbusting",tagcol='amb')

# 633 Hupperets ankle (SCENE)
V('OA-633','scene')
mk('OA-633','INJ_ankle','INJURY  #3','Rolled your ankle?|Stop the *next one*.','grn','HUPPERETS ET AL. 2009 · BMJ',
 ["One wrong step off a curb, and your ankle rolls. Two weeks later, it feels fine.","But the real risk comes after. Re-injury is common in the first year.","Researchers followed five hundred twenty-two athletes, aged twelve to seventy, after an ankle sprain.","Half did an eight-week home balance program. Three short sessions a week. No therapist needed.","Re-sprains dropped by thirty-five percent. Nine people trained, one sprain prevented.","Self-reported sprains, and athletes only. But the program was free and simple.","Therefore, 'feels fine' is not the finish line.","Today: stand on the injured leg for thirty seconds. Then eyes closed. Then on a pillow.","Send this to someone who just rolled an ankle."],
 [["Rolled your ankle?|Stop the *next one*.","grn"],["Re-injury:|*common*.","amb"],["*522* athletes,|12 to 70.","ice"],["*8-week* home|balance program.","ice"],["Re-sprains:|*-35 %*.","grn"],["Self-reported.","amb"],["Fine ≠|*finished*.","amb"],["*30 s* one leg.|Eyes closed.","grn"],None],
 [["ANKLE","sprain","amb"],["RISK","year 1","amb"],["RCT","n = 522","ice"],["PROGRAM","3×/wk, 8 wk","ice"],["RECURRENCE","-35 %","grn"],["DATA","self-report","amb"],None,["TRY IT","balance","grn"],None],
 [["ILLUSTRATION",""],None,["HUPPERETS ET AL. 2009","BMJ · RCT"],None,["NNT 9",""],None,None,["OUR TAKEAWAY",NMA]],
 {'ankle':rd('a_ankle.png'),'ach':rd('a_achilles.png')},{'lunge':{'src':'v_lunge.mp4'}},
 [img('ankle',0,2,[('Feels fine?','amb',0)]),paper(2,4,'THE BMJ · 2009','Effect of unsupervised home based proprioceptive training on recurrences of ankle sprain','HUPPERETS ET AL.',{'to':522,'sub':['ATHLETES · AGE 12-70'],'size':220}),
  {'type':'ring','from':4,'to':6,'pct':.35,'big':'-35 %','sub':['RISK OF ANOTHER SPRAIN','WITHIN 1 YEAR'],'col':'grn'},
  img('ach',6,7,[('Fine is not finished','amb',6)]),clip('lunge',7,8,[('30 s on one leg','grn',7)],.6),
  end(8,'INJURY',[["Train the",'ink'],["*balance*.",'grn'],["Send this.",'ink']],'Send this.','HUPPERETS ET AL. 2009 · '+NMA)],
 "Ankle sprain recovery: an 8-week home balance program cut repeat ankle sprains by 35 % in a randomized trial of 522 athletes.\nHave you ever sprained the same ankle twice?\nSource: Hupperets et al., BMJ 2009 (RCT, n = 522, age 12-70). Self-reported sprains.\nSend this to someone who just rolled an ankle.\n#osteoathletic #anklesprain #balance #injuryprevention #sportsinjury",tagcol='grn')

# 634 LEAP (VERSUS)
V('OA-634','versus')
mk('OA-634','HIP_leap','HIP  #2','Side hip pain:|*shot or exercise*?','grn','MELLOR ET AL. 2018 · BMJ',
 ["Side hip pain when you lie on it. A cortisone shot, or exercise?","Choose. The shot is faster. But is it better?","Two hundred four people, mostly women in their fifties, with gluteal tendon pain.","One shot. Or eight weeks of education and exercise. Or wait and see.","At eight weeks, both the shot and the exercise beat waiting.","But at one year, exercise won. Seventy-eight percent improved, versus fifty-seven with the shot and fifty-two waiting.","So the shot was a sprint. Exercise was the marathon winner.","Side hip pain? Ask for load-management education and a gluteal strength program.","Send this to someone who can't sleep on their side."],
 [["Side hip pain:|*shot or exercise*?","grn"],["*Choose*.","amb"],["*204* people,|mostly 50s.","ice"],["Shot, exercise,|or *wait*.","ice"],["8 weeks:|both beat *waiting*.","ice"],["1 year: *78 %*|vs *57 %* vs *52 %*.","grn"],["Exercise:|*marathon winner*.","grn"],["Glute *strength*.","grn"],None],
 [["HIP","gluteal tendon","amb"],["QUIZ","choose","amb"],["RCT","n = 204","ice"],["ARMS","3","ice"],["8 WEEKS","shot ≈ exercise","ice"],["52 WEEKS","78 vs 57 %","grn"],None,["TRY IT","glutes","grn"],None],
 [["ILLUSTRATION",""],None,["MELLOR ET AL. 2018","BMJ · LEAP TRIAL"],None,None,["GLOBAL SUCCESS",""],None,["OUR TAKEAWAY",NMA]],
 {'hip':rd('a_hip.png'),'tendon':rd('a_tendon_spring.png')},{'lunge':{'src':'v_lunge.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'tendon','label':'SHOT','col':'ice','at':0},'right':{'img':'hip','label':'EXERCISE','col':'ice','at':0}},
  paper(2,4,'THE BMJ · 2018','Education plus exercise versus corticosteroid injection use versus a wait and see approach on global outcome and pain from gluteal tendinopathy','MELLOR ET AL.',{'to':204,'sub':['PARTICIPANTS'],'size':220}),
  bars(4,7,'IMPROVED AT 1 YEAR',[row('WAIT AND SEE',52,'gry',4,'# %'),row('CORTISONE SHOT',57,'amb',4,'# %'),row('EDUC. + EXERCISE',78,'grn',4,'# %')],90,'MELLOR ET AL. 2018',stamps=[stp(6,'WINNER','LONG TERM','grn',780,1350)]),
  clip('lunge',7,8,[('Glute strength program','grn',7)],.6),
  end(8,'HIP',[["Load it.",'ink'],["*Win* long.",'grn'],["Send this.",'ink']],'Send this.','MELLOR ET AL. 2018 · '+NMA)],
 "Side hip pain (gluteal tendinopathy): education plus exercise beat a cortisone shot at 1 year (78 % vs 57 % improved), though both helped at 8 weeks.\nDoes your hip hurt when you lie on that side?\nSource: Mellor et al., BMJ 2018 (LEAP RCT, n = 204, mean age 55). Talk to your doctor or physio.\nSend this to someone who can't sleep on their side.\n#osteoathletic #hippain #tendinopathy #physio #over50",tagcol='grn')

# 635 Hörder (MYSTERY)
V('OA-635','mystery')
mk('OA-635','BRAIN_fitwomen','BRAIN  #7','A bike test at 50 that|*predicted dementia*.','ice','HÖRDER ET AL. 2018 · NEUROLOGY',
 ["In nineteen sixty-eight, women did one bike test. Forty-four years later, it predicted their dementia risk.","Here's how.","One hundred ninety-one Swedish women, average age fifty, cycled until exhaustion. Then researchers waited.","Over four decades, they tracked who developed dementia.","Five percent of the fittest women developed it. Twenty-five percent of the medium group.","Compared with medium fitness, high fitness meant eighty-eight percent lower risk. Onset came about ten years later.","It's observational, small, and fitness was measured only once. A link, not proof.","But midlife fitness looks like brain insurance. Push your cardio this week until you're breathing hard.","Send this to a woman in her forties or fifties."],
 [["A bike test at 50 that|*predicted dementia*.","ice"],["*How*?","amb"],["*191* women,|avg *50*.","ice"],["*44* years|of follow-up.","ice"],["Fittest: *5 %*.|Medium: *25 %*.","grn"],["*-88 %*.|~*10 years* later.","grn"],["*Link*, not proof.","amb"],["Push your|*cardio*.","grn"],None],
 [["DEMENTIA","fitness","ice"],["QUESTION","how?","amb"],["COHORT","n = 191","ice"],["FOLLOW-UP","44 years","ice"],["DEMENTIA","5 vs 25 %","grn"],["HR","0.12","grn"],["TYPE","observational","amb"],["TRY IT","cardio","grn"],None],
 [["ILLUSTRATION",""],None,["HÖRDER ET AL. 2018","NEUROLOGY · COHORT"],None,["AAN PRESS RELEASE",""],["VS MEDIUM FITNESS",""],["MEASURED ONCE",""],["OUR TAKEAWAY",NMA]],
 {'brain':rd('a_brain.png'),'heart':rd('a_heart.png')},{'run':{'src':'v_run.mp4'}},
 [img('brain',0,2,[('One bike test','ice',0)]),paper(2,4,'NEUROLOGY · 2018','Midlife cardiovascular fitness and dementia: a 44-year longitudinal population study in women','HÖRDER ET AL.',{'to':191,'sub':['WOMEN · AVG AGE 50'],'size':220}),
  bars(4,6,'DEVELOPED DEMENTIA · 44 YEARS',[row('MEDIUM FITNESS',25,'amb',4,'# %'),row('HIGH FITNESS',5,'grn',4,'# %')],35,'HÖRDER ET AL. 2018 · ASSOCIATION'),
  img('heart',6,7,[('Link, not proof','amb',6)]),clip('run',7,8,[('Push your cardio','grn',7)],.7),
  end(8,'BRAIN',[["Fit heart,",'ink'],["*sharper* brain.",'grn'],["Send this.",'ink']],'Send this.','HÖRDER ET AL. 2018 · '+NMA)],
 "Midlife fitness and dementia: Swedish women with high fitness at about 50 had 88 % lower dementia risk over 44 years than moderately fit women (5 % vs 25 % developed it).\nHow fit were you at 50, or how fit are you now?\nSource: Hörder et al., Neurology 2018 (cohort, n = 191 women). Observational, fitness measured once: linked, not proof.\nSend this to a woman in her forties or fifties.\n#osteoathletic #brainhealth #dementia #cardio #womenshealth")

# 636 Howden (SCENE)
V('OA-636','scene')
mk('OA-636','HEART_reverse','HEART  #10','Can a 50-year-old|*un-age* their heart?','grn','HOWDEN ET AL. 2018 · CIRCULATION',
 ["You're fifty-three. You've sat at a desk for decades. Your heart has quietly stiffened.","Is that permanent? A Dallas research team tested it.","Sixty-one healthy but inactive middle-aged adults. Average age fifty-three.","Half did two years of exercise, building to four or five sessions a week, including intervals. Half did yoga and balance.","The exercise group's fitness rose eighteen percent. And their heart muscle became less stiff.","Fifty-three finished, and it took real commitment. Results may not apply to everyone.","Therefore, middle age seems to be a window, not a wall.","This week: one long easy session, one interval session, and strength on top.","Send this to someone who just turned fifty."],
 [["Can a 50-year-old|*un-age* their heart?","grn"],["*Permanent*?","amb"],["*61* adults,|avg *53*.","ice"],["*2 years*,|4-5×/week.","ice"],["Fitness *+18 %*.|Heart *less stiff*.","grn"],["Real *commitment*.","amb"],["A *window*,|not a wall.","grn"],["Long, intervals,|*strength*.","grn"],None],
 [["HEART","stiffness","red"],["QUESTION","reversible?","amb"],["RCT","n = 61","ice"],["DOSE","2 years","ice"],["VO2MAX","+18 %","grn"],["COMPLETED","53","amb"],None,["TRY IT","mix","grn"],None],
 [["ILLUSTRATION",""],None,["HOWDEN ET AL. 2018","CIRCULATION · RCT"],None,["LV STIFFNESS",""],None,None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png')},{'run':{'src':'v_run.mp4'},'dl':{'src':'v_deadlift.mp4'}},
 [img('heart',0,2,[('Quietly stiffening','red',0)]),paper(2,4,'CIRCULATION · 2018','Reversing the cardiac effects of sedentary aging in middle age','HOWDEN ET AL.',{'to':61,'sub':['ADULTS · AVG 53'],'size':220}),
  cards(4,6,[('FITNESS (VO2MAX)','+18 %','grn','✓',4),('HEART STIFFNESS','Reduced','grn','✓',4)]),
  img('heart',6,7,[('A window, not a wall','grn',6)]),clip('run',7,8,[('Long · intervals · strength','grn',7)],.7),
  end(8,'HEART',[["Middle age:",'ink'],["a *window*.",'grn'],["Send this.",'ink']],'Send this.','HOWDEN ET AL. 2018 · '+NMA)],
 "Reverse heart aging in middle age: 2 years of progressive exercise raised fitness by 18 % and reduced heart stiffness in previously inactive adults around 53.\nHow many hard cardio sessions did you do this week?\nSource: Howden et al., Circulation 2018 (RCT, n = 61, 53 completed). Demanding program; talk to your doctor before starting intense training.\nSend this to someone who just turned 50.\n#osteoathletic #hearthealth #cardio #hiit #over50",tagcol='grn')

# 637 Smith core (MYTH)
V('OA-637','myth')
mk('OA-637','MC25_core','MYTH CHECK  #25','Weak core causes|*back pain*?','amb','SMITH ET AL. 2014 · BMC MUSCULOSKELET DISORD',
 ["Strengthen your core to fix your back. Everyone has heard that.","Let's put the core on trial.","Researchers pooled twenty-nine studies on core stability exercises for back pain.","Compared with doing nothing, core training helped a little.","But compared with any other kind of exercise, there was no meaningful difference.","Walking, general strength, yoga: all about as good.","Verdict: half true. Core work helps. But not because the core is special.","Pick the exercise you enjoy and will keep doing. That's your best core program.","Send this to someone doing endless planks for their back."],
 [["Weak core causes|*back pain*?","amb"],["On *trial*.","amb"],["*29* studies.","ice"],["vs nothing:|*a little better*.","grn"],["vs other exercise:|*no difference*.","amb"],["Walking, yoga:|*as good*.","ice"],["Verdict:|*half true*.","amb"],["The one you'll|*keep doing*.","grn"],None],
 [["CORE","back pain","amb"],["CLAIM","core is key","amb"],["META","29 studies","ice"],["VS CONTROL","small benefit","grn"],["VS EXERCISE","no difference","amb"],None,["VERDICT","half true","amb"],["TRY IT","enjoy it","grn"],None],
 [["ILLUSTRATION",""],None,["SMITH ET AL. 2014","BMC MSK DISORD · META"],["CLINICALLY SMALL",""],["PAIN + DISABILITY",""],None,["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'sling':rd('a_oblique_sling.png'),'tlf':rd('a_tlfascia.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('sling',0,2,[('Strengthen your core?','amb',0)]),paper(2,3,'BMC MUSCULOSKELETAL DISORDERS · 2014','An update of stabilisation exercises for low back pain: a systematic review with meta-analysis','SMITH ET AL.',{'to':29,'sub':['STUDIES'],'size':220}),
  cards(3,7,[('VS NO TREATMENT','A little better','grn','✓',3),('VS OTHER EXERCISE','No difference','amb','≈',4),('VERDICT','Half true','amb','~',6)]),
  clip('walk',7,8,[('The one you keep doing','grn',7)],.9),
  end(8,'MYTH CHECK',[["Any",'ink'],["*exercise*.",'grn'],["Send this.",'ink']],'Send this.','SMITH ET AL. 2014 · '+NMA,tagcol='amb')],
 "Core stability exercises for back pain: across 29 studies, they helped a little vs no treatment but were no better than other types of exercise.\nHow many planks do you do for your back?\nSource: Smith, Littlewood & May, BMC Musculoskeletal Disorders 2014 (systematic review and meta-analysis).\nSend this to someone doing endless planks for their back.\n#osteoathletic #corestrength #backpain #exercise #mythbusting",tagcol='amb')

# 638 Parreira kinesio (MYTH)
V('OA-638','myth')
mk('OA-638','MC26_tape','MYTH CHECK  #26','Colorful tape|for *back pain*?','red','PARREIRA ET AL. 2014 · J PHYSIOTHER',
 ["Colorful tape on athletes' backs. It lifts the skin and eases pain. Supposedly.","Let's test the claim properly.","One hundred forty-eight people with chronic low back pain got taped twice a week for four weeks.","Half got the tape applied by the manual, with tension that wrinkles the skin. Half got the same tape, no tension.","After four weeks: no meaningful difference in pain or disability.","At six months: still no difference.","Verdict: wrong. The special technique did nothing extra. Any effect seems to come from the tape and the attention.","Skip paying for taping sessions. Spend the time on movement you can do yourself.","Send this to someone who swears by kinesio tape."],
 [["Colorful tape|for *back pain*?","red"],["Test the *claim*.","amb"],["*148* people,|4 weeks.","ice"],["Real technique|vs *no tension*.","ice"],["4 weeks:|*no difference*.","red"],["6 months:|*still none*.","red"],["Verdict:|*wrong*.","red"],["Move *yourself*.","grn"],None],
 [["KINESIO TAPE","back pain","red"],["CLAIM","lifts skin","amb"],["RCT","n = 148","ice"],["SHAM","no tension","ice"],["4 WEEKS","no difference","red"],["6 MONTHS","no difference","red"],["VERDICT","wrong","red"],["TRY IT","move","grn"],None],
 [["ILLUSTRATION",""],None,["PARREIRA ET AL. 2014","J PHYSIOTHER · RCT"],None,["PAIN + DISABILITY",""],["ARAUJO ET AL. 2018","PHYSIOTHERAPY"],["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'tlf':rd('a_tlfascia.png'),'back':rd('a_backline.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('back',0,2,[('Lifts the skin?','red',0)]),paper(2,3,'JOURNAL OF PHYSIOTHERAPY · 2014','Kinesio Taping to generate skin convolutions is not better than sham taping for people with chronic non-specific low back pain','PARREIRA ET AL.',{'to':148,'sub':['PARTICIPANTS'],'size':220}),
  {'type':'compare','from':3,'to':7,'left':{'img':'tlf','label':'REAL TAPING','col':'ice','at':3},'right':{'img':'tlf','label':'SHAM TAPING','col':'gry','at':3},'stamps':[stp(4,'SAME','4 WEEKS + 6 MONTHS','amb',540,1000),stp(6,'WRONG','THE CLAIM','red',540,1420)]},
  clip('dl',7,8,[('Move yourself','grn',7)],.7),
  end(8,'MYTH CHECK',[["Tape",'ink'],["≠ *treatment*.",'red'],["Send this.",'ink']],'Send this.','PARREIRA ET AL. 2014 · '+NMA,tagcol='red')],
 "Kinesio tape for back pain: taping by the official technique was no better than sham taping for pain or disability at 4 weeks or 6 months.\nHave you ever been taped for back pain?\nSource: Parreira et al., Journal of Physiotherapy 2014 (RCT, n = 148); 6-month follow-up Araujo et al., Physiotherapy 2018.\nSend this to someone who swears by kinesio tape.\n#osteoathletic #kinesiotape #backpain #physiotherapy #mythbusting",tagcol='red')

# 639 Sinaki (SCENE)
V('OA-639','scene')
mk('OA-639','BONES_crunch','BONES  #17','Osteoporosis?|*Careful with crunches*.','red','SINAKI & MIKKELSEN 1984 · ARCH PHYS MED REHABIL',
 ["She has osteoporosis. Every morning, she does twenty sit-ups to keep her core strong.","The intention is great. But the direction might matter.","At Mayo Clinic, fifty-nine women with spinal osteoporosis did different exercise programs for one to six years.","Some did bending-forward exercises like sit-ups. Some did back-extension exercises. Some did both, some neither.","New spine fractures: eighty-nine percent in the forward-bending group. Sixteen percent with extension.","It's an old, small study, not fully randomized. But guidelines still echo its message.","Therefore, with osteoporosis, loaded forward bending deserves caution.","Swap crunches for back extensions, bird dogs and planks. Ask a physio for a bone-safe plan.","Send this to someone with osteoporosis who does sit-ups."],
 [["Osteoporosis?|*Careful with crunches*.","red"],["*Direction*|matters.","amb"],["*59* women,|spine osteoporosis.","ice"],["Bending *forward*|vs *extension*.","ice"],["New fractures:|*89 %* vs *16 %*.","red"],["Old, *small* study.","amb"],["Forward bending:|*caution*.","amb"],["Extensions,|*bird dogs*.","grn"],None],
 [["OSTEOPOROSIS","spine","red"],["IDEA","direction","amb"],["STUDY","n = 59","ice"],["GROUPS","4","ice"],["FRACTURES","89 vs 16 %","red"],["EVIDENCE","small, old","amb"],None,["TRY IT","extension","grn"],None],
 [["ILLUSTRATION",""],None,["SINAKI & MIKKELSEN 1984","ARCH PHYS MED REHABIL"],None,["1-6 YEAR FOLLOW-UP",""],["NOT FULLY RANDOMIZED",""],None,["TALK TO A PHYSIO",NMA]],
 {'lumbar':rd('a_lumbar.png'),'osteo':rd('a_bone_osteo.png'),'spine':rd('a_spine_full.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('spine',0,2,[('20 sit-ups a day','amb',0)]),paper(2,4,'ARCH PHYS MED REHABIL · 1984','Postmenopausal spinal osteoporosis: flexion versus extension exercises','SINAKI & MIKKELSEN · MAYO CLINIC',{'to':59,'sub':['WOMEN · AGE 49-60'],'size':220}),
  bars(4,6,'NEW SPINE FRACTURES',[row('EXTENSION',16,'grn',4,'# %'),row('FLEXION (SIT-UPS)',89,'red',4,'# %')],100,'SINAKI & MIKKELSEN 1984 · SMALL STUDY'),
  img('osteo',6,7,[('Caution with bending','amb',6)]),clip('dl',7,8,[('Back extensions · bird dogs','grn',7)],.7),
  end(8,'BONES',[["Extend,",'ink'],["don't *crunch*.",'red'],["Send this.",'ink']],'Send this.','SINAKI & MIKKELSEN 1984 · '+NMA,tagcol='red')],
 "Osteoporosis and sit-ups: in a Mayo Clinic study, 89 % of women doing forward-bending exercises had new spine fractures, vs 16 % doing back-extension exercises.\nDo you do crunches or sit-ups?\nSource: Sinaki & Mikkelsen, Arch Phys Med Rehabil 1984 (n = 59 women with spinal osteoporosis). Old, small, not fully randomized. Ask a physio for a bone-safe plan.\nSend this to someone with osteoporosis who does sit-ups.\n#osteoathletic #osteoporosis #spinehealth #coreworkout #over50",tagcol='red')

# 640 Friedly epidural (VERSUS)
V('OA-640','versus')
mk('OA-640','BACK_epidural','BACK  #18','Steroid in the spine|vs *numbing only*.','amb','FRIEDLY ET AL. 2014 · NEJM',
 ["Spinal stenosis. Leg pain when you walk. A steroid injection into the spine, or just a numbing shot?","Which one do you think wins?","Four hundred patients, average age sixty-eight, with stenosis and moderate to severe leg pain.","Half got steroid plus lidocaine. Half got lidocaine alone. Double-blind.","Both groups improved. And at six weeks, there was no meaningful difference between them.","So the steroid added little. And some had side effects like disturbed morning cortisol.","The winner: neither clearly. The numbing shot did about as well.","Before repeat steroid shots, ask what the evidence says. And ask about physical therapy.","Send this to someone scheduled for a spinal injection."],
 [["Steroid in the spine|vs *numbing only*.","amb"],["Which *wins*?","amb"],["*400* patients,|avg *68*.","ice"],["Steroid + lidocaine|vs *lidocaine*.","ice"],["6 weeks:|*no real difference*.","amb"],["Steroid added|*little*.","amb"],["Winner:|*neither*.","red"],["Ask about|*physio*.","grn"],None],
 [["STENOSIS","injection","amb"],["QUIZ","which?","amb"],["RCT","n = 400","ice"],["BLINDING","double","ice"],["6 WEEKS","no difference","amb"],["STEROID","little added","amb"],None,["TRY IT","physio","grn"],None],
 [["ILLUSTRATION",""],None,["FRIEDLY ET AL. 2014","NEJM · LESS TRIAL"],None,["RMDQ + LEG PAIN",""],None,None,["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png'),'disc':rd('a_disc.png')},{'walk':{'src':'v_carry.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'lumbar','label':'STEROID','col':'ice','at':0},'right':{'img':'lumbar','label':'NUMBING ONLY','col':'gry','at':0}},
  paper(2,4,'N ENGL J MED · 2014','A randomized trial of epidural glucocorticoid injections for spinal stenosis','FRIEDLY ET AL.',{'to':400,'sub':['PATIENTS · AVG 68'],'size':220}),
  {'type':'compare','from':4,'to':7,'left':{'img':'disc','label':'STEROID + LIDOCAINE','col':'ice','at':4},'right':{'img':'disc','label':'LIDOCAINE','col':'gry','at':4},'stamps':[stp(4.5,'SAME','AT 6 WEEKS','amb',540,1000)]},
  clip('walk',7,8,[('Ask about physio','grn',7)],.9),
  end(8,'BACK',[["Ask what",'ink'],["the *steroid* adds.",'amb'],["Send this.",'ink']],'Send this.','FRIEDLY ET AL. 2014 · '+NMA)],
 "Epidural steroid injections for spinal stenosis: in a 400-patient double-blind trial, steroid plus lidocaine was no better than lidocaine alone at 6 weeks.\nHave you been offered a spinal injection?\nSource: Friedly et al., NEJM 2014 (LESS RCT, n = 400, mean age 68). Talk to your doctor about all options.\nSend this to someone scheduled for a spinal injection.\n#osteoathletic #spinalstenosis #backpain #sciatica #over60",tagcol='amb')

# 641 Haake acupuncture (MYSTERY)
V('OA-641','mystery')
mk('OA-641','BACK_acu','BACK  #19','Fake acupuncture|*beat* standard care.','amb','HAAKE ET AL. 2007 · ARCH INTERN MED',
 ["The fake needles worked almost as well as the real ones. And both beat standard care.","How does that make sense?","One thousand one hundred sixty-two Germans with chronic low back pain, for eight years on average.","Real acupuncture. Fake acupuncture, shallow needles in random spots. Or standard care with meds, physio and exercise.","Improved after six months: forty-eight percent real, forty-four percent fake, twenty-seven percent standard.","Real versus fake: no significant difference. So where you needle didn't matter much.","One possible reason: the ritual, the attention, the expectation of relief.","If acupuncture helps you, fine. But know it's not the points. Pair it with movement.","Send this to someone who swears by acupuncture."],
 [["Fake acupuncture|*beat* standard care.","amb"],["*How*?","amb"],["*1,162*|patients.","ice"],["Real, *fake*,|or standard.","ice"],["*48 %*, *44 %*,|*27 %*.","grn"],["Real ≈ *fake*.","amb"],["*Ritual*|and expectation.","ice"],["Pair it with|*movement*.","grn"],None],
 [["ACUPUNCTURE","back pain","amb"],["QUESTION","how?","amb"],["RCT","n = 1,162","ice"],["ARMS","3","ice"],["RESPONSE","48/44/27 %","grn"],["REAL vs SHAM","n.s.","amb"],["ONE REASON","expectation","ice"],["TRY IT","move too","grn"],None],
 [["ILLUSTRATION",""],None,["HAAKE ET AL. 2007","ARCH INTERN MED · GERAC"],None,["RESPONDERS AT 6 MONTHS",""],None,["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'back':rd('a_backline.png'),'brain':rd('a_brain.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('back',0,2,[('Fake ≈ real?','amb',0)]),paper(2,4,'ARCH INTERN MED · 2007','German acupuncture trials (GERAC) for chronic low back pain','HAAKE ET AL.',{'to':1162,'sub':['PATIENTS'],'size':200}),
  bars(4,6,'IMPROVED AT 6 MONTHS',[row('STANDARD CARE',27.4,'gry',4,'# %',1),row('FAKE ACUPUNCTURE',44.2,'amb',4,'# %',1),row('REAL ACUPUNCTURE',47.6,'grn',4,'# %',1)],60,'HAAKE ET AL. 2007'),
  img('brain',6,7,[('Ritual · expectation','ice',6)]),clip('walk',7,8,[('Pair it with movement','grn',7)],.9),
  end(8,'BACK',[["It's not",'ink'],["the *points*.",'amb'],["Send this.",'ink']],'Send this.','HAAKE ET AL. 2007 · '+NMA)],
 "Acupuncture for chronic back pain: in the GERAC trial, real acupuncture (48 %) and fake acupuncture (44 %) both beat standard care (27 %), with no significant difference between real and fake.\nHave you tried acupuncture?\nSource: Haake et al., Archives of Internal Medicine 2007 (RCT, n = 1,162, mean age 50).\nSend this to someone who swears by acupuncture.\n#osteoathletic #acupuncture #backpain #placebo #lowbackpain",tagcol='amb')

# 642 IMST (SCENE)
V('OA-642','scene')
mk('OA-642','HEART_breath','HEART  #11','5 minutes of breathing.|*Lower blood pressure*?','grn','CRAIGHEAD ET AL. 2021 · JAHA',
 ["Blood pressure creeping up, and no time for the gym?","What if five minutes on the couch could help?","Thirty-six adults, aged fifty to seventy-nine, with above-normal blood pressure.","Half breathed hard through a resistance device, thirty breaths a day, six days a week, for six weeks. Half did a fake, easy version.","The real group's systolic blood pressure dropped about nine points. Similar to many blood pressure drugs.","Small study, six weeks only. And it doesn't replace medication or exercise.","Therefore, breathing muscles can be trained like any other muscle.","Ask your doctor about an inspiratory muscle trainer. Thirty hard breaths a day.","Send this to someone with high blood pressure."],
 [["5 minutes of breathing.|*Lower blood pressure*?","grn"],["*5 min*|on the couch?","amb"],["*36* adults,|50 to 79.","ice"],["*30* hard breaths,|6 weeks.","ice"],["Systolic:|*-9 mmHg*.","grn"],["*Small*, short.","amb"],["Train your|*breathing*.","grn"],["*30* breaths/day.","grn"],None],
 [["BLOOD PRESSURE","high-normal","red"],["DOSE","5 min","amb"],["RCT","n = 36","ice"],["PROTOCOL","30/day, 6 wk","ice"],["SYSTOLIC","-9 mmHg","grn"],["EVIDENCE","small","amb"],None,["TRY IT","IMST","grn"],None],
 [["ILLUSTRATION",""],None,["CRAIGHEAD ET AL. 2021","JAHA · RCT"],["VS SHAM TRAINING",""],["DOUBLE-BLIND",""],None,None,["TALK TO YOUR DOCTOR",NMA]],
 {'rib':rd('a_ribcage.png'),'heart':rd('a_heart.png')},{},
 [img('heart',0,2,[('No time?','amb',0)]),paper(2,3,'J AM HEART ASSOC · 2021','Time-efficient inspiratory muscle strength training lowers blood pressure','CRAIGHEAD ET AL.',{'to':36,'sub':['ADULTS · AGE 50-79'],'size':220}),
  img('rib',3,4,[('30 resisted breaths','ice',3)]),
  {'type':'ring','from':4,'to':6,'pct':.09,'big':'-9','sub':['MMHG SYSTOLIC','AFTER 6 WEEKS'],'col':'grn'},
  img('rib',6,8,[('30 breaths a day','grn',7)]),
  end(8,'HEART',[["Breathe",'ink'],["*harder*.",'grn'],["Send this.",'ink']],'Send this.','CRAIGHEAD ET AL. 2021 · '+NMA)],
 "Lower blood pressure with breathing: 30 resisted breaths a day (about 5 minutes) lowered systolic blood pressure by about 9 mmHg in 6 weeks in adults 50-79.\nWould you try 5 minutes of breath training a day?\nSource: Craighead et al., Journal of the American Heart Association 2021 (double-blind RCT, n = 36). Small study; does not replace medication. Talk to your doctor.\nSend this to someone with high blood pressure.\n#osteoathletic #bloodpressure #hearthealth #breathing #over50",tagcol='grn')

# 643 Cold showers (MYTH)
V('OA-643','myth')
mk('OA-643','MC27_cold','MYTH CHECK  #27','Cold showers stop|you *getting sick*?','amb','BUIJZE ET AL. 2016 · PLOS ONE',
 ["Cold showers boost your immune system. You'll never get sick. That's the claim.","Let's put it on trial.","Three thousand eighteen Dutch workers, aged eighteen to sixty-five.","They ended their hot shower with thirty, sixty or ninety seconds of cold, for a month. Or showered normally.","The cold showerers called in sick twenty-nine percent less.","But they weren't sick fewer days. They just kept working through it.","Verdict: half true. You don't get sick less. You might feel more able to function.","Want to try? End your shower with thirty seconds cold. Thirty is as good as ninety.","Send this to the cold shower evangelist you know."],
 [["Cold showers stop|you *getting sick*?","amb"],["On *trial*.","amb"],["*3,018*|workers.","ice"],["*30-90 s*|cold.","ice"],["Sick leave:|*-29 %*.","grn"],["Sick days:|*no change*.","red"],["Verdict:|*half true*.","amb"],["*30 s* cold.","grn"],None],
 [["COLD SHOWER","immunity","amb"],["CLAIM","never sick","amb"],["RCT","n = 3,018","ice"],["DOSE","30-90 s","ice"],["ABSENCE","-29 %","grn"],["ILLNESS DAYS","no change","red"],["VERDICT","half true","amb"],["TRY IT","30 s","grn"],None],
 [["ILLUSTRATION",""],None,["BUIJZE ET AL. 2016","PLOS ONE · RCT"],None,["SELF-REPORTED",""],None,["OUR VERDICT",""],["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},{},
 [img('mito',0,2,[('Never sick?','amb',0)]),paper(2,4,'PLOS ONE · 2016','The effect of cold showering on health and work: a randomized controlled trial','BUIJZE ET AL.',{'to':3018,'sub':['ADULTS · AGE 18-65'],'size':200}),
  cards(4,7,[('SICK LEAVE','29 % less','grn','✓',4),('DAYS ACTUALLY ILL','No change','red','✗',5),('VERDICT','Half true','amb','~',6)]),
  img('heart',7,8,[('30 seconds is enough','grn',7)]),
  end(8,'MYTH CHECK',[["Cold, yes.",'ink'],["*Immune*? No.",'amb'],["Send this.",'ink']],'Send this.','BUIJZE ET AL. 2016 · '+NMA,tagcol='amb')],
 "Do cold showers prevent illness? In a 3,018-person trial, cold shower finishers took 29 % fewer sick days off work, but were not ill on fewer days.\nDo you end your shower cold?\nSource: Buijze et al., PLOS ONE 2016 (RCT, age 18-65, self-reported). 30 seconds worked as well as 90.\nSend this to the cold shower evangelist you know.\n#osteoathletic #coldshower #immunesystem #health #mythbusting",tagcol='amb')

# 644 SAMSON (MYSTERY)
V('OA-644','mystery')
mk('OA-644','HEART_statin','HEART  #12','Statin side effects?|The *placebo* did it too.','amb','WOOD ET AL. 2020 · NEJM',
 ["Muscle aches made them quit their statins. Then dummy pills caused the same aches.","Here's how researchers found out.","Sixty people, average age sixty-six, who had stopped statins due to side effects.","Each got twelve monthly bottles. Four with a statin. Four with a dummy pill. Four empty.","Symptoms were much higher on any pill month than on empty months. Statin and dummy pill: nearly the same.","Ninety percent of the symptom burden showed up with the dummy pill too. It's called the nocebo effect.","Side effects are real for some people. But expectation plays a big role.","Never stop or restart a statin alone. Talk to your doctor about trying again with a plan.","Send this to someone who quit their statin."],
 [["Statin side effects?|The *placebo* did it too.","amb"],["How they *found out*.","amb"],["*60* people,|avg *66*.","ice"],["Statin, dummy,|or *empty*.","ice"],["Statin ≈ *dummy*.","amb"],["*90 %* of symptoms:|nocebo.","red"],["*Real* for some.","amb"],["Talk to your|*doctor*.","grn"],None],
 [["STATINS","side effects","amb"],["DESIGN","n-of-1","ice"],["RCT","n = 60","ice"],["BOTTLES","12","ice"],["SYMPTOMS","16.3 vs 15.4","amb"],["NOCEBO","90 %","red"],None,["TRY IT","doctor","grn"],None],
 [["ILLUSTRATION",""],None,["WOOD ET AL. 2020","NEJM · SAMSON"],None,["SYMPTOM SCORE 0-100",""],["NOCEBO RATIO 0.90",""],None,["NEVER STOP MEDS ALONE",NMA]],
 {'cr':rd('a_creatine.png'),'fiber':rd('a_fiber.png'),'brain':rd('a_brain.png')},{},
 [img('fiber',0,2,[('Muscle aches','amb',0)]),paper(2,3,'N ENGL J MED · 2020','N-of-1 trial of a statin, placebo, or no treatment to assess side effects','WOOD ET AL. · SAMSON',{'to':60,'sub':['PATIENTS · AVG 66'],'size':220}),
  img('cr',3,4,[('Statin · dummy · empty','ice',3)]),
  bars(4,6,'SYMPTOM SCORE (0-100)',[row('EMPTY MONTHS',8,'gry',4,'#'),row('DUMMY PILL',15.4,'amb',4,'#',1),row('STATIN',16.3,'red',4,'#',1)],20,'WOOD ET AL. 2020 · NOCEBO RATIO 0.90'),
  img('brain',6,8,[('Talk to your doctor','grn',7)]),
  end(8,'HEART',[["Expectation",'ink'],["*hurts* too.",'amb'],["Send this.",'ink']],'Send this.','WOOD ET AL. 2020 · '+NMA)],
 "Statin side effects and the nocebo effect: in the SAMSON trial, 90 % of the symptoms people felt on a statin also appeared on a dummy pill.\nHave you or someone you know stopped a statin because of side effects?\nSource: Wood et al., NEJM 2020 (SAMSON n-of-1 trial, n = 60, mean age 66). Never stop or restart medication without your doctor.\nSend this to someone who quit their statin.\n#osteoathletic #statins #nocebo #hearthealth #over60",tagcol='amb')

# 645 Jena weather (MYTH)
V('OA-645','myth')
mk('OA-645','MC28_rain','MYTH CHECK  #28','Your knee knows|*rain is coming*?','amb','JENA ET AL. 2017 · BMJ',
 ["My knee always aches before it rains. Millions of people say it.","So researchers put it on trial with big data.","They took over eleven million doctor visits by one point five million Americans over sixty-five.","Then they matched every visit with local rainfall that day and that week.","Joint or back pain visits on rainy days: six point three five percent. On dry days: six point three nine.","No meaningful difference. Not even in people with rheumatoid arthritis.","Verdict: probably wrong. Doctor visits aren't the same as daily pain, so it can't be fully ruled out.","Next time your knee aches, don't blame the clouds. Check your sleep, your load, your movement.","Send this to someone who predicts the weather with their joints."],
 [["Your knee knows|*rain is coming*?","amb"],["On *trial*.","amb"],["*11 million+*|visits.","ice"],["Matched with|*rainfall*.","ice"],["Rainy *6.35 %*.|Dry *6.39 %*.","amb"],["No *difference*.","red"],["Verdict:|*probably wrong*.","red"],["Check sleep,|*load*, movement.","grn"],None],
 [["WEATHER","joint pain","amb"],["CLAIM","rain = pain","amb"],["DATA","11.7 M visits","ice"],["MATCH","rainfall","ice"],["PAIN VISITS","6.35 vs 6.39 %","amb"],["RA SUBGROUP","no link","red"],["VERDICT","probably wrong","red"],["TRY IT","check load","grn"],None],
 [["ILLUSTRATION",""],None,["JENA ET AL. 2017","BMJ · CLAIMS ANALYSIS"],None,["ADJUSTED",""],None,["OBSERVATIONAL",""],["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'hand':rd('a_hand.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('knee',0,2,[('Rain is coming?','amb',0)]),paper(2,4,'THE BMJ · 2017','Association between rainfall and diagnoses of joint or back pain: retrospective claims analysis','JENA ET AL.',{'to':11673392,'sub':['OUTPATIENT VISITS'],'size':160}),
  bars(4,7,'VISITS FOR JOINT OR BACK PAIN',[row('RAINY DAYS',6.35,'amb',4,'# %',2),row('DRY DAYS',6.39,'gry',4,'# %',2)],8,'JENA ET AL. 2017 · NO MEANINGFUL LINK',stamps=[stp(6,'WRONG?','PROBABLY','red',780,1300)]),
  clip('walk',7,8,[('Check sleep · load','grn',7)],.9),
  end(8,'MYTH CHECK',[["Not the",'ink'],["*clouds*.",'amb'],["Send this.",'ink']],'Send this.','JENA ET AL. 2017 · '+NMA,tagcol='amb')],
 "Does rain make joint pain worse? In 11 million doctor visits by adults over 65, visits for joint or back pain were no more common on rainy days (6.35 % vs 6.39 %).\nDo your joints predict the weather?\nSource: Jena et al., BMJ 2017 (observational claims analysis, 1.55 million Medicare patients). Doctor visits are not the same as daily pain, so a link can't be fully ruled out.\nSend this to someone who predicts the weather with their joints.\n#osteoathletic #jointpain #arthritis #weather #mythbusting",tagcol='amb')

# 646 Verheggen (VERSUS)
V('OA-646','versus')
mk('OA-646','METAB_visceral','METABOLISM  #6','Belly fat: *diet*|or *exercise*?','ice','VERHEGGEN ET AL. 2016 · OBESITY REVIEWS',
 ["Belly fat. The deep kind around your organs. Diet or exercise?","Place your bet before the numbers.","Researchers pooled one hundred seventeen studies with almost five thousand people.","They measured that deep belly fat directly, with scans.","Diet made the scale drop more. But exercise trended toward cutting more deep belly fat.","That trend wasn't statistically certain. And both clearly worked.","So if the scale isn't moving, don't quit. Your deepest fat may still be shrinking.","Measure your waist, not just your weight. And keep training.","Send this to someone frustrated with the scale."],
 [["Belly fat: *diet*|or *exercise*?","ice"],["Place your *bet*.","amb"],["*117* studies,|~4,800 people.","ice"],["Measured by|*scans*.","ice"],["Scale: *diet*.|Deep fat: *exercise*?","grn"],["A *trend*,|not certain.","amb"],["Don't *quit*.","grn"],["Measure your|*waist*.","grn"],None],
 [["VISCERAL FAT","diet vs exercise","ice"],["QUIZ","bet","amb"],["META","117 studies","ice"],["METHOD","CT/MRI","ice"],["WEIGHT","diet more","ice"],["VAT","exercise trend","amb"],None,["TRY IT","waist","grn"],None],
 [["ILLUSTRATION",""],None,["VERHEGGEN ET AL. 2016","OBESITY REVIEWS · META"],None,["P = 0.08 FOR VAT",""],None,None,["OUR TAKEAWAY",NMA]],
 {'kid':rd('a_kidneys.png'),'rib':rd('a_ribcage.png')},{'run':{'src':'v_run.mp4'},'dl':{'src':'v_deadlift.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'kid','label':'DIET','col':'ice','at':0},'right':{'img':'rib','label':'EXERCISE','col':'ice','at':0}},
  paper(2,4,'OBESITY REVIEWS · 2016','Exercise training versus hypocaloric diet: distinct effects on body weight and visceral adipose tissue','VERHEGGEN ET AL.',{'to':117,'sub':['STUDIES · 4,815 PEOPLE'],'size':220}),
  cards(4,6,[('BODY WEIGHT','Diet wins','ice','✓',4),('DEEP BELLY FAT','Exercise, trend','grn','~',4),('BOTH','Work','grn','✓',5)]),
  clip('run',6,8,[('Measure your waist','grn',7)],.7),
  end(8,'METABOLISM',[["Waist >",'ink'],["*weight*.",'grn'],["Send this.",'ink']],'Send this.','VERHEGGEN ET AL. 2016 · '+NMA)],
 "Visceral belly fat, diet or exercise: in 117 studies, diet lowered body weight more, while exercise trended toward a larger drop in deep belly fat measured by scans.\nDo you track your waist or only your weight?\nSource: Verheggen et al., Obesity Reviews 2016 (meta-analysis, n = 4,815). The exercise advantage was a trend, not statistically certain.\nSend this to someone frustrated with the scale.\n#osteoathletic #bellyfat #visceralfat #weightloss #over40")

# 647 TREAT (MYSTERY)
V('OA-647','mystery')
mk('OA-647','METAB_fasting','METABOLISM  #7','16:8 fasting.|What *did* they lose?','red','LOWE ET AL. 2020 · JAMA INTERN MED',
 ["Sixteen hours of fasting a day, for three months. They lost weight. But what kind?","That's the question this trial answered.","One hundred sixteen adults with overweight, average age forty-six.","Half ate only from noon to eight p.m. Half ate three regular meals.","Weight loss was small. One point two percent versus zero point eight. Not a real difference.","But in the subgroup scanned in person, about two thirds of the weight lost was lean mass.","No protein targets or strength training were included. That may matter a lot.","If you fast, protect your muscle. Eat enough protein and lift at least twice a week.","Send this to someone doing sixteen-eight."],
 [["16:8 fasting.|What *did* they lose?","red"],["The *question*.","amb"],["*116* adults,|avg *46*.","ice"],["Noon to 8 pm|vs *3 meals*.","ice"],["Weight:|*1.2 %* vs *0.8 %*.","amb"],["*~2/3* of loss:|lean mass.","red"],["No protein,|*no lifting*.","amb"],["Protein *+*|lift *2×*.","grn"],None],
 [["FASTING","16:8","red"],["QUESTION","what lost?","amb"],["RCT","n = 116","ice"],["DURATION","12 weeks","ice"],["WEIGHT","n.s.","amb"],["LEAN MASS","~65 % of loss","red"],["DESIGN","no exercise","amb"],["TRY IT","protein + lift","grn"],None],
 [["ILLUSTRATION",""],None,["LOWE ET AL. 2020","JAMA INTERN MED · TREAT"],None,["VS CONSISTENT MEALS",""],["IN-PERSON SUBGROUP · DXA",""],None,["OUR TAKEAWAY",NMA]],
 {'fiber':rd('a_fiber.png'),'thigh':rd('a_thigh_xs2.png')},{'dl':{'src':'v_deadlift.mp4'}},
 [img('thigh',0,2,[('What kind of weight?','red',0)]),paper(2,4,'JAMA INTERNAL MEDICINE · 2020','Effects of time-restricted eating on weight loss and other metabolic parameters','LOWE ET AL. · TREAT',{'to':116,'sub':['ADULTS · AVG 46'],'size':220}),
  bars(4,5,'WEIGHT LOST · 12 WEEKS',[row('3 MEALS',0.75,'gry',4,'# %',2),row('16:8',1.17,'amb',4,'# %',2)],2,'LOWE ET AL. 2020 · NOT SIGNIFICANT'),
  {'type':'ring','from':5,'to':7,'pct':.65,'big':'~65 %','sub':['OF WEIGHT LOST','WAS LEAN MASS'],'col':'red'},
  clip('dl',7,8,[('Protein + lift 2×','grn',7)],.7),
  end(8,'METABOLISM',[["Fast?",'ink'],["Protect *muscle*.",'grn'],["Send this.",'ink']],'Send this.','LOWE ET AL. 2020 · '+NMA,tagcol='red')],
 "16:8 intermittent fasting and muscle: in the TREAT trial, weight loss was small and not different from regular meals, and in the scanned subgroup about two thirds of the weight lost was lean mass.\nDo you do intermittent fasting?\nSource: Lowe et al., JAMA Internal Medicine 2020 (RCT, n = 116, 12 weeks). No protein targets or strength training were included.\nSend this to someone doing 16:8.\n#osteoathletic #intermittentfasting #musclemass #weightloss #protein",tagcol='red')

# 648 Cramps (SCENE)
V('OA-648','scene')
mk('OA-648','MUSCLE_cramps','MUSCLE  #15','Night leg cramps?|*Stretch before bed*.','grn','HALLEGRAEFF ET AL. 2012 · J PHYSIOTHER',
 ["At two a.m., your calf locks into a cramp. You jump out of bed in pain.","Most people reach for magnesium. But there may be something simpler.","Eighty adults over fifty-five with night leg cramps took part in a six-week trial.","Half stretched their calves and hamstrings right before sleep. Three minutes. Half didn't.","The stretchers had about one fewer cramp per night. And the cramps were less painful.","One small trial. Other studies on stretching are mixed. But it's free and safe.","Therefore, a three-minute bedtime routine is worth testing.","Tonight: calf stretch against the wall, hamstring stretch, ten seconds each, three times per leg.","Send this to someone who wakes up with cramps."],
 [["Night leg cramps?|*Stretch before bed*.","grn"],["Simpler than|*pills*?","amb"],["*80* adults,|55+.","ice"],["*3 min*|before sleep.","ice"],["*~1* fewer|cramp per night.","grn"],["*One* small trial.","amb"],["Worth *testing*.","grn"],["Calf *+*|hamstring.","grn"],None],
 [["CRAMPS","night","amb"],["IDEA","stretch","amb"],["RCT","n = 80","ice"],["DOSE","3 min nightly","ice"],["FREQUENCY","-1.2/night","grn"],["EVIDENCE","mixed","amb"],None,["TRY IT","bedtime","grn"],None],
 [["ILLUSTRATION",""],None,["HALLEGRAEFF ET AL. 2012","J PHYSIOTHER · RCT"],None,["VS NO STRETCHING",""],["OTHER TRIALS MIXED",""],None,["OUR TAKEAWAY",NMA]],
 {'ach':rd('a_achilles.png'),'thigh':rd('a_thigh_xs.png')},{'lunge':{'src':'v_lunge.mp4'}},
 [img('ach',0,2,[('2 a.m. cramp','amb',0)]),paper(2,4,'JOURNAL OF PHYSIOTHERAPY · 2012','Stretching before sleep reduces the frequency and severity of nocturnal leg cramps in older adults','HALLEGRAEFF ET AL.',{'to':80,'sub':['ADULTS · 55+'],'size':220}),
  cards(4,6,[('CRAMPS PER NIGHT','About 1 fewer','grn','✓',4),('SEVERITY','Lower','grn','✓',4),('EVIDENCE','One small trial','amb','!',5)]),
  img('thigh',6,7,[('Free and safe','grn',6)]),clip('lunge',7,8,[('Calf + hamstring stretch','grn',7)],.6),
  end(8,'MUSCLE',[["Stretch.",'ink'],["Then *sleep*.",'grn'],["Send this.",'ink']],'Send this.','HALLEGRAEFF ET AL. 2012 · '+NMA)],
 "Night leg cramps: 3 minutes of calf and hamstring stretching before bed cut cramps by about one per night in adults over 55 in a 6-week trial.\nHow often do cramps wake you up?\nSource: Hallegraeff et al., Journal of Physiotherapy 2012 (RCT, n = 80, age 55+). One small trial; other studies are mixed. See a doctor if cramps are frequent.\nSend this to someone who wakes up with cramps.\n#osteoathletic #legcramps #stretching #sleep #over50",tagcol='grn')

# 649 WalkBack (VERSUS)
V('OA-649','versus')
mk('OA-649','BACK_walkback','BACK  #20','Back pain coming back?|*Walk*.','grn','POCOVI ET AL. 2024 · LANCET',
 ["Pain-free again? For now. Walking program, or nothing?","Most people choose nothing. They feel fine.","Seven hundred one adults, average age fifty-four, who had just recovered from low back pain.","Half got a personal walking plan and six physio education sessions over six months. Half got nothing.","The walkers stayed pain-free almost twice as long. Two hundred eight days, versus one hundred twelve.","Not everyone stuck to it, and pain still returned for many. But much later.","So doing nothing lost. Walking won.","Recovered from back pain? Build up to thirty minutes of walking, five days a week.","Send this to someone whose back pain keeps coming back."],
 [["Back pain coming back?|*Walk*.","grn"],["Most choose|*nothing*.","amb"],["*701* adults,|avg *54*.","ice"],["Walking plan|vs *nothing*.","ice"],["Pain-free:|*208* vs *112* days.","grn"],["Pain still|*returned* later.","amb"],["Walking *won*.","grn"],["*30 min*,|5×/week.","grn"],None],
 [["BACK PAIN","recurrence","amb"],["DEFAULT","nothing","amb"],["RCT","n = 701","ice"],["PROGRAM","6 months","ice"],["DAYS PAIN-FREE","208 vs 112","grn"],["CAVEAT","recurrence","amb"],None,["TRY IT","walk","grn"],None],
 [["ILLUSTRATION",""],None,["POCOVI ET AL. 2024","LANCET · WALKBACK"],None,["MEDIAN DAYS TO RECURRENCE",""],None,None,["OUR TAKEAWAY",NMA]],
 {'lumbar':rd('a_lumbar.png')},{'walk':{'src':'v_carry.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'lumbar','label':'WALKING','col':'ice','at':0},'right':{'img':'lumbar','label':'NOTHING','col':'gry','at':0}},
  paper(2,4,'THE LANCET · 2024','Effectiveness and cost-effectiveness of an individualised, progressive walking and education intervention for the prevention of low back pain recurrence','POCOVI ET AL. · WALKBACK',{'to':701,'sub':['ADULTS · AVG 54'],'size':220}),
  bars(4,7,'DAYS UNTIL PAIN CAME BACK',[row('NOTHING',112,'gry',4,'#'),row('WALKING PROGRAM',208,'grn',4,'#')],240,'POCOVI ET AL. 2024 · MEDIAN',stamps=[stp(6,'WINNER','WALKING','grn',780,1300)]),
  clip('walk',7,8,[('30 min · 5× a week','grn',7)],1),
  end(8,'BACK',[["Walk it",'ink'],["*forward*.",'grn'],["Send this.",'ink']],'Send this.','POCOVI ET AL. 2024 · '+NMA)],
 "Preventing back pain from coming back: a personal walking program plus education nearly doubled the time to recurrence (208 vs 112 days) in 701 adults.\nHow many times has your back pain come back?\nSource: Pocovi et al., The Lancet 2024 (WalkBack RCT, n = 701, mean age 54).\nSend this to someone whose back pain keeps coming back.\n#osteoathletic #backpain #walking #lowbackpain #over50",tagcol='grn')

# 650 Carpal tunnel (VERSUS)
V('OA-650','versus')
mk('OA-650','HAND_carpal','HAND  #1','Carpal tunnel:|*splint or surgery*?','ice','GERRITSEN ET AL. 2002 · JAMA',
 ["Numb fingers at night. Carpal tunnel. Wrist splint, or surgery?","Most people hope the splint will do it. Make your guess.","One hundred seventy-six patients, average age forty-nine.","Half got a night splint. Half got surgery to release the nerve.","At three months, surgery won. Eighty percent success, versus fifty-four with the splint.","At eighteen months, still ninety versus seventy-five. And forty-one percent of the splint group ended up having surgery anyway.","So this time, the operation actually won. Not every surgery is overrated.","Numbness that keeps coming back? Don't wait forever. Ask for a nerve test and discuss surgery.","Send this to someone who shakes out their hands at night."],
 [["Carpal tunnel:|*splint or surgery*?","ice"],["Make your *guess*.","amb"],["*176* patients,|avg *49*.","ice"],["Splint vs|*surgery*.","ice"],["3 months:|*80 %* vs *54 %*.","grn"],["*41 %* of splint|group: surgery later.","amb"],["Surgery *won*.","grn"],["Ask for a|*nerve test*.","grn"],None],
 [["CARPAL TUNNEL","hand","ice"],["QUIZ","guess","amb"],["RCT","n = 176","ice"],["ARMS","2","ice"],["3 MONTHS","80 vs 54 %","grn"],["18 MONTHS","90 vs 75 %","grn"],None,["TRY IT","nerve test","grn"],None],
 [["ILLUSTRATION",""],None,["GERRITSEN ET AL. 2002","JAMA · RCT"],None,["SUCCESS RATE",""],["CROSSOVER 41 %",""],None,["OUR TAKEAWAY",NMA]],
 {'hand':rd('a_hand.png')},{},
 [{'type':'compare','from':0,'to':4,'left':{'img':'hand','label':'SPLINT','col':'ice','at':0},'right':{'img':'hand','label':'SURGERY','col':'ice','at':0}},
  bars(4,7,'SUCCESS RATE',[row('SPLINT · 3 MO',54,'gry',4,'# %'),row('SURGERY · 3 MO',80,'grn',4,'# %'),row('SPLINT · 18 MO',75,'gry',5,'# %'),row('SURGERY · 18 MO',90,'grn',5,'# %')],100,'GERRITSEN ET AL. 2002',bh=100,gap=45,stamps=[stp(6,'WINNER','SURGERY','grn',780,1450)]),
  img('hand',7,8,[('Ask for a nerve test','grn',7)]),
  end(8,'HAND',[["Sometimes",'ink'],["surgery *wins*.",'grn'],["Send this.",'ink']],'Send this.','GERRITSEN ET AL. 2002 · '+NMA)],
 "Carpal tunnel syndrome, splint or surgery: surgery won at 3 months (80 % vs 54 % success) and 18 months (90 % vs 75 %), and 41 % of the splint group had surgery anyway.\nDo your fingers go numb at night?\nSource: Gerritsen et al., JAMA 2002 (RCT, n = 176, mean age 49). Talk to your doctor about a nerve test.\nSend this to someone who shakes out their hands at night.\n#osteoathletic #carpaltunnel #handpain #surgery #over40")

# 651 Kohrt VO2 (MYSTERY)
V('OA-651','mystery')
mk('OA-651','HEART_vo2old','HEART  #13','At 65, your heart still|*trains like at 25*.','grn','KOHRT ET AL. 1991 · J APPL PHYSIOL',
 ["Sixty-five-year-olds improved their fitness just as much, in percent, as young adults usually do.","How is that possible, if aging slows everything down?","One hundred ten healthy but inactive men and women, aged sixty to seventy-one.","They walked and jogged about four days a week, forty-five minutes, at a challenging pace. For nine to twelve months.","Their aerobic fitness rose by twenty-four percent on average. Men and women alike.","Age, sex and starting fitness didn't change how well they responded.","It was a dedicated, supervised program. But the body clearly still adapts.","Start with brisk walking four days a week. Then add short jogging bursts.","Send this to someone over sixty who thinks it's too late."],
 [["At 65, your heart still|*trains like at 25*.","grn"],["*How*?","amb"],["*110* adults,|60 to 71.","ice"],["*4×*/week,|45 min.","ice"],["Fitness:|*+24 %*.","grn"],["Age didn't|*matter*.","grn"],["Supervised|*program*.","amb"],["Walk, then|*jog bursts*.","grn"],None],
 [["VO2MAX","60-71","grn"],["QUESTION","how?","amb"],["STUDY","n = 110","ice"],["DOSE","4×45 min","ice"],["VO2MAX","+24 %","grn"],["RESPONSE","same as young","grn"],["SETTING","supervised","amb"],["TRY IT","walk/jog","grn"],None],
 [["ILLUSTRATION",""],None,["KOHRT ET AL. 1991","J APPL PHYSIOL"],["80 % OF MAX HEART RATE",""],["9-12 MONTHS",""],None,None,["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'mito':rd('a_mito.png')},{'run':{'src':'v_run.mp4'},'walk':{'src':'v_carry.mp4'}},
 [img('heart',0,2,[('Still trainable','grn',0)]),paper(2,4,'J APPL PHYSIOL · 1991','Effects of gender, age, and fitness level on response of VO2max to training in 60-71 yr olds','KOHRT ET AL.',{'to':110,'sub':['ADULTS · AGE 60-71'],'size':220}),
  {'type':'ring','from':4,'to':6,'pct':.24,'big':'+24 %','sub':['AEROBIC FITNESS','AFTER 9-12 MONTHS'],'col':'grn'},
  img('mito',6,7,[('Supervised program','amb',6)]),clip('run',7,8,[('Walk, then jog bursts','grn',7)],.7),
  end(8,'HEART',[["Never",'ink'],["*too old*.",'grn'],["Send this.",'ink']],'Send this.','KOHRT ET AL. 1991 · '+NMA)],
 "Can you improve fitness after 60? In 110 adults aged 60-71, 9-12 months of walking and jogging raised VO2max by 24 %, the same relative gain seen in young people.\nWhen did you last get properly out of breath?\nSource: Kohrt et al., Journal of Applied Physiology 1991 (n = 110). Supervised program; talk to your doctor before starting hard training.\nSend this to someone over 60 who thinks it's too late.\n#osteoathletic #vo2max #cardio #healthyaging #over60",tagcol='grn')

# 652 Golf (MYSTERY)
V('OA-652','mystery')
mk('OA-652','LONGEVITY_golf','LONGEVITY  #3','Golfers lived|*5 years longer*?','ice','FARAHMAND ET AL. 2009 · SCAND J MED SCI SPORTS',
 ["Swedish golfers died forty percent less often than people of the same age, sex and income.","Golf? Really? Let's see why.","Researchers linked over three hundred thousand golfers to the national death registry.","They compared them with the general population, matched for age, sex and socioeconomic status.","Death rate: forty percent lower. That's roughly five more years of life. The best players did best.","It's observational. Healthier people may simply choose golf. A link, not proof.","One possible reason: four to five hours outside, walking several miles, socially, into old age.","Find your golf: an outdoor activity with walking and friends that you'll keep doing at eighty.","Send this to your golf buddy."],
 [["Golfers lived|*5 years longer*?","ice"],["*Golf*? Really?","amb"],["*300,000+*|golfers.","ice"],["Matched by age,|sex, *income*.","ice"],["Deaths: *-40 %*.|~*5 years*.","grn"],["*Link*, not proof.","amb"],["Hours of|*walking*, outside.","ice"],["Find *your* golf.","grn"],None],
 [["GOLF","longevity","ice"],["QUESTION","why?","amb"],["COHORT","300,818","ice"],["MATCHING","SES","ice"],["SMR","0.60","grn"],["TYPE","observational","amb"],["ONE REASON","walking","ice"],["TRY IT","find yours","grn"],None],
 [["ILLUSTRATION",""],None,["FARAHMAND ET AL. 2009","SCAND J MED SCI SPORTS"],None,["SMR 0.60",""],["ASSOCIATION",""],["ONE POSSIBLE REASON",""],["OUR TAKEAWAY",NMA]],
 {'heart':rd('a_heart.png'),'ob':rd('a_oblique_sling.png')},{'walk':{'src':'v_carry.mp4'}},
 [img('ob',0,2,[('Golf?','amb',0)]),paper(2,4,'SCAND J MED SCI SPORTS · 2009','Golf: a game of life and death. Reduced mortality in Swedish golf players','FARAHMAND ET AL.',{'to':300818,'sub':['GOLFERS'],'size':180}),
  {'type':'ring','from':4,'to':6,'pct':.4,'big':'-40 %','sub':['DEATH RATE','≈ 5 YEARS LONGER'],'col':'grn'},
  img('heart',6,7,[('Walking · outside · social','ice',6)]),clip('walk',7,8,[('Find your golf','grn',7)],.9),
  end(8,'LONGEVITY',[["Walk.",'ink'],["Outside. *Together*.",'grn'],["Send this.",'ink']],'Send this.','FARAHMAND ET AL. 2009 · '+NMA)],
 "Golf and longevity: in 300,000+ Swedish golfers, death rates were 40 % lower than in people of the same age, sex and income, roughly 5 extra years of life.\nWhat's your outdoor activity?\nSource: Farahmand et al., Scandinavian Journal of Medicine & Science in Sports 2009 (cohort, n = 300,818). Observational: linked, not proof.\nSend this to your golf buddy.\n#osteoathletic #golf #longevity #walking #healthyaging")

# 653 Topical NSAID (VERSUS)
V('OA-653','versus')
mk('OA-653','KNEE_gel','KNEE  #9','Pain gel vs *placebo gel*|for knee arthritis.','amb','DERRY ET AL. 2016 · COCHRANE',
 ["Rub-on pain gel for an arthritic knee, or a gel with no drug in it. How big is the difference?","Guess before you hear it.","A Cochrane review looked at thirty-nine trials with almost eleven thousand people, mostly with knee arthritis.","They compared diclofenac or ketoprofen gel with the same gel, minus the drug.","With the real gel, about six in ten had their pain cut roughly in half. With the placebo gel, five in ten.","So it helps about one extra person in ten. And diclofenac caused more mild skin reactions.","The winner: the real gel, but by less than you'd think. The rubbing and the ritual do a lot.","If gel helps you, use it before activity. Then keep your knee moving and strong.","Send this to someone with a tube of pain gel on their nightstand."],
 [["Pain gel vs *placebo gel*|for knee arthritis.","amb"],["*Guess*.","amb"],["*39* trials,|~11,000 people.","ice"],["Drug gel vs|*no-drug gel*.","ice"],["Pain halved:|*6* vs *5* in 10.","grn"],["*+1* in 10.|Skin reactions.","amb"],["Real gel wins.|*Barely*.","amb"],["Gel, then|*move*.","grn"],None],
 [["KNEE OA","gel","amb"],["QUIZ","guess","amb"],["COCHRANE","39 RCTs","ice"],["DRUGS","diclofenac","ice"],["RESPONDERS","6 vs 5 in 10","grn"],["NNT","~10","amb"],None,["TRY IT","then move","grn"],None],
 [["ILLUSTRATION",""],None,["DERRY ET AL. 2016","COCHRANE REVIEW"],None,["≥ 50 % PAIN RELIEF · 6-12 WK",""],["MILD SKIN REACTIONS",""],None,["OUR TAKEAWAY",NMA]],
 {'knee':rd('a_knee_acl.png'),'hand':rd('a_hand.png')},{'step':{'src':'v_stepup.mp4'}},
 [{'type':'compare','from':0,'to':2,'left':{'img':'knee','label':'DRUG GEL','col':'ice','at':0},'right':{'img':'knee','label':'PLACEBO GEL','col':'gry','at':0}},
  paper(2,4,'COCHRANE REVIEW · 2016','Topical NSAIDs for chronic musculoskeletal pain in adults','DERRY ET AL.',{'to':39,'sub':['TRIALS · 10,857 PEOPLE'],'size':220}),
  {'type':'grid','from':4,'to':5,'n':10,'on':6,'col':'grn','label':'6 IN 10 · DRUG GEL'},
  {'type':'grid','from':5,'to':7,'n':10,'on':5,'col':'amb','label':'5 IN 10 · PLACEBO GEL'},
  clip('step',7,8,[('Gel, then move','grn',7)],.8),
  end(8,'KNEE',[["Rub it.",'ink'],["Then *move* it.",'grn'],["Send this.",'ink']],'Send this.','DERRY ET AL. 2016 · '+NMA)],
 "Topical pain gel for knee arthritis: diclofenac or ketoprofen gel halved pain in about 6 in 10 people vs 5 in 10 with a placebo gel.\nDo you use a pain gel?\nSource: Derry et al., Cochrane 2016 (39 trials, n = 10,857, mostly knee OA). Diclofenac caused more mild skin reactions. Talk to your pharmacist or doctor.\nSend this to someone with a tube of pain gel on their nightstand.\n#osteoathletic #kneepain #osteoarthritis #painrelief #over50",tagcol='amb')

if __name__=='__main__':
    import sys,random,collections
    only=sys.argv[1:]
    ids=sorted(S);random.seed(6140);vv=['fraser']*27+['arthur']*13;random.shuffle(vv);VM=dict(zip(ids,vv))
    print(collections.Counter(SH.values()))
    f1=[S[k]['say'][0].split()[0].lower() for k in ids];print('dup first words',[w for w,c in collections.Counter(f1).items() if c>1])
    for k,v in S.items():
        if only and k not in only: continue
        d=os.path.join(OUT,k);os.makedirs(d,exist_ok=True);vf=os.path.join(d,'voice_choice.txt')
        if os.path.exists(vf): v['voice']=open(vf).read().strip()
        else: v['voice']=VM[k];open(vf,'w').write(v['voice'])
        v['id']=k;v['shape']=SH.get(k)
        json.dump(v,open(os.path.join(d,'spec.json'),'w'),indent=1,ensure_ascii=False);print(k,v['voice'],len(' '.join(v['say'])))
