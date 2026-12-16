# -*- coding: utf-8 -*-
"""
Fio's B2 First Journal: student-facing content (British English).

Edit this file after each class, then run build_journal.py.
Mini-markup in any text:  **bold**   *italic*   ~~wrong~~ (red, crossed out)   ++right++ (green)
Status words: "done" = done in class · "pend" = still to do · "check" = to check in class
NEVER put teacher-only information here (exam-level decision, fees, scale conversions).
Word families and scores are read automatically from the Excel files: don't copy them here.
"""

UPDATED_AFTER = "Class 8 (Wed 16 Dec 2026)"

# =====================================================================================
# A. CLASS RECAPS  (newest first is done by the builder; just append a new dict)
# =====================================================================================
# ---- TEMPLATE: copy this block, change the values, paste it at the END of RECAPS ----
# dict(
#     num=6, date="Day DD Mon 2026", title="Short title of the class",
#     status="done",                     # done | partly | next
#     learned=[("Topic", "one-line explanation")],
#     vocab=["word or chunk", "..."],
#     grammar=["rule in one line"],
#     examples=["A model sentence."],
#     mistakes=[("~~what you said~~", "++correct version++", "why, in a few words")],
#     tips=["Pamela's tip in one line"],
#     practice=["What we practised (exercise / slides)"],
#     pending=["What we didn't finish → next class"],
#     homework=[("Task", "pend")],       # done | pend | check
# ),
# ---------------------------------------------------------------------------------------

RECAPS = [
    dict(
        num=1, date="Fri 27 Nov 2026", title="Getting to know the exam · diagnostic & Speaking Part 1",
        status="done",
        learned=[
            ("Diagnostic", "a grammar & vocabulary test, a short writing and a speaking interview, to see where you are"),
            ("Speaking Part 1", "the examiner asks about you: home, studies, free time, plans"),
            ("Past and future", "past events → past simple (*I visited*); plans → *will* / *going to*"),
        ],
        vocab=["face a challenge", "challenging", "difficulty (n) / difficult (adj)", "fun ≠ funny",
               "go to the gym / work out", "make a decision", "a medical internship"],
        grammar=["*In the future* → future form: I **will** study / I'm **going to** study",
                 "Last holiday → past simple: I **visited**"],
        examples=["I like to face challenges.", "The trip was fun, but the film wasn't funny."],
        mistakes=[("~~affront difficulties~~", "++face difficulties++", "*afrontar* = face (false friend)"),
                  ("~~In the future I studied…~~", "++In the future I will study…++", "future time → future form"),
                  ("~~Last holiday I visit…~~", "++Last holiday I visited…++", "finished past → past simple"),
                  ("~~take up a decision~~", "++make a decision++", "*tomar una decisión* = **make** a decision")],
        tips=["Answer with **2 ideas + a linker**: *and, but, because*."],
        practice=["Diagnostic test · Speaking Part 1 questions · practice slides 28–30"],
        pending=[],
        homework=[("Watch the video and write a comment about it", "done")],
    ),
    dict(
        num=2, date="Mon 30 Nov 2026", title="Future forms, will or would? & -ed sounds",
        status="partly",
        learned=[
            ("Future", "**will** (decisions, predictions) · **going to** (plans) · **present continuous** (arrangements)"),
            ("will or would?", "Spanish -ré → **will** (*iré* → I will go) · -ría → **would** (*iría* → I would go)"),
            ("-ed sounds", "/ɪd/ after t / d (*visited*), /t/ (*watched*), /d/ (*played*)"),
            ("Linkers", "**but** joins two ideas · **although** starts the contrast · *It's worth + -ing*"),
        ],
        vocab=["fillers (not *muletillas*)", "It's worth it / It's worth studying", "although", "make mistakes"],
        grammar=["*Although it's expensive, I like it.* (no *but* after *although*)",
                 "Past advice: could / should **have + past participle**"],
        examples=["I'm meeting my friends on Saturday.", "Isabella could have used the correct verbs."],
        mistakes=[("~~They had a lot of mistakes~~", "++They made a lot of mistakes++", "**make** a mistake"),
                  ("~~muletillas~~", "++fillers++", "learn the English word"),
                  ("~~Isabella could use the correct verbs~~", "++Isabella could have used…++", "about the past → could have + p.p."),
                  ("~~a best pronunciation, a best fluently~~", "++better pronunciation · speak more fluently++", "compare with before → better")],
        tips=["When you don't know a word, say *Well… / Let me think…* instead of *eh*."],
        practice=["Future forms · will vs would · -ed pronunciation"],
        pending=["Word families, the Speaking Part 1 formula and the Kahoot → moved to Class 3"],
        homework=[("Listening Part 1 (official sample paper)", "done"),
                  ("Write your reflection on the video", "done")],
    ),
    dict(
        num=3, date="Wed 2 Dec 2026", title="Listening feedback, linkers & your first word formation",
        status="done",
        learned=[
            ("Listening Part 1", "listen for **both** speakers and for **opinions**, not just one word"),
            ("Linkers", "*although* · *but* · *however* (However, + comma, new sentence)"),
            ("Word families", "one root, many words: decide → decision → decisive → decisively"),
            ("Use of English Part 3", "before you write, ask 3 questions: **noun / adjective / verb / adverb? positive / negative? singular / plural?**"),
            ("Speaking Part 1 formula", "**idea + linker + reason**"),
        ],
        vocab=["advice (uncountable)", "a trip", "It's all about organisation", "get distracted",
               "scientist", "importance", "concentration", "tired / tiring"],
        grammar=["Purpose: **to + verb** (I study **to** have a family) · **for + noun** (for my family)"],
        examples=["I prefer studying alone, so I would stay in a library.",
                  "Although I'm tired, I study every day."],
        mistakes=[("~~an advice / advices~~", "++some advice / a piece of advice++", "advice is uncountable"),
                  ("~~The first travel that I travel alone~~", "++The first trip I took alone++", "trip = countable noun"),
                  ("~~I think all is a organization~~", "++I think it's all about organisation++", "fixed phrase"),
                  ("~~I can be distraction~~", "++I can get distracted++", "how I feel → -ed adjective"),
                  ("~~for have a family~~", "++to have a family++", "why? + verb → to")],
        tips=["Don't know a word? Don't switch to Spanish: **describe it in English**."],
        practice=["Use of English Part 3 'Why sleep matters' · will or would? · error hunt · Kahoot S03"],
        pending=[],
        homework=[("Record yourself: 6 Speaking Part 1 answers with linkers", "done"),
                  ("Chat exercises: error hunt and will / would", "done")],
    ),
    dict(
        num=4, date="Fri 4 Dec 2026", title="advice, trips & purpose: to or for? · make or do?",
        status="partly",
        learned=[
            ("Countable or not?", "**advice, information, homework, news, travel, luggage** are uncountable: no *a*, no *-s*"),
            ("to or for?", "Why? + verb → **to** · Why? + noun → **for** · What is it for? → **for + -ing**"),
            ("make or do?", "**make** = create (a mistake, a decision, progress) · **do** = tasks (homework, an exam, exercise)"),
        ],
        vocab=["a piece of advice", "a lot of homework", "The news is good.", "a check-up",
               "make progress", "do your best", "do exercise"],
        grammar=["✘ *for have* · ✘ *for to have* → ✔ **to have**",
                 "*error* is formal: in conversation say **mistake**"],
        examples=["My mum gave me some good advice.", "I'm studying medicine to help people.",
                  "A stethoscope is used for listening to the heart.", "I made a lot of mistakes in the test."],
        mistakes=[("~~I will like a glass of water~~", "++I would like a glass of water++", "polite request → would"),
                  ("~~I might have errors~~", "++I might make mistakes++", "make a mistake"),
                  ("~~important / difficult / healthy~~ (Part 3)", "++importance / difficulty / unhealthy++", "check the word class first")],
        tips=["Spanish *para* + verb → **to** + verb. Never *for have*."],
        practice=["Feedback on your chat answers and on Part 3 · error hunt · countable, to / for, make / do exercises"],
        pending=["New word families: distract, organise, trip",
                 "Don't know the word? Describe it!",
                 "Speaking Part 2: compare two photos", "Kahoot S04"],
        homework=[("Homework not set yet: we stopped at the break", "check")],
    ),
    dict(
        num=5, date="Fri 11 Dec 2026", title="Speaking Part 2: your first long turn · verb patterns",
        status="done",
        learned=[("Speaking Part 2", "compare two photos and answer the question, for 1 minute"),
                 ("Gerunds & infinitives", "first look: some verbs take -ing, others take to (full map next class)")],
        vocab=["first aid", "injured", "on the pitch", "a football player", "patient", "empathetic"],
        grammar=["Describe photos with the present continuous: she **is helping**…"],
        examples=["Both photos show people helping others.", "He seems to have hurt his leg."],
        mistakes=[("~~women~~ (one person)", "++a woman++ /ˈwʊmən/", "singular · no /g/ before /w/"),
                  ("~~she gives help to football student~~", "++she's helping a football player++", "present continuous for photos"),
                  ("~~the man have a contusion~~", "++the man has / might have an injury++", "he + has"),
                  ("~~give help for the people that needs~~", "++help others who need help++", "help + person · people need"),
                  ("~~like patient and empty~~", "++seem patient and empathetic++", "seem + adjective · empty = vacío")],
        tips=["Part 2 = **COMPARE** (*whereas*) + **ANSWER** the question (*I think … because…*)."],
        practice=["Speaking Part 2 'Helping others' · you learnt a model answer with a cue card"],
        pending=[],
        homework=[("Speaking Part 2 pack: learn Version 2, record it, exercises 1–6", "pend")],
    ),
    dict(
        num=6, date="Sat 12 Dec 2026", title="Gerunds & infinitives: the complete map · -ed or -ing adjectives?",
        status="done",
        learned=[("Gerunds & infinitives", "after some verbs → **-ing** (enjoy, avoid, give up) · after others → **to** (want, refuse, manage)"),
                 ("-ed or -ing adjectives?", "**-ed** = how you feel (*I'm bored*) · **-ing** = the thing that makes you feel it (*the film is boring*)")],
        vocab=["risk + -ing = arriesgarse a", "avoid + -ing = evitar", "don't mind + -ing = no me importa",
               "give up + -ing = dejar de / rendirse", "refuse + to = negarse a", "manage + to = lograr",
               "can't afford + to = no poder permitirse", "seem + to = parecer"],
        grammar=["verb + **-ing**: enjoy, avoid, risk, don't mind, give up",
                 "verb + **to**: want, refuse, manage, afford, seem",
                 "*I'm tired* (how I feel) · *the trip was tiring* (the thing)"],
        examples=["I avoid drinking coffee at night.", "I don't mind studying on Sundays.",
                  "She managed to pass the exam.", "I can't afford to buy a new phone.",
                  "He seems to be tired.", "Medicine is an interesting degree, and I'm very interested in it."],
        mistakes=[],
        tips=["Learn each new verb **with its pattern**: not *avoid*, but **avoid + -ing**."],
        practice=["Your homework and your audio · the big map of gerunds & infinitives · -ed / -ing adjectives"],
        pending=[],
        homework=[("Study guide Gerunds & infinitives: write REAL sentences about YOUR life with verbs from boxes 1, 2 and 3 (-ing · to · person + to)", "pend")],
    ),
    dict(
        num=7, date="Mon 14 Dec 2026 · online", title="Your first B2 essay (Writing Part 1) · the or no the?",
        status="done",
        learned=[("The essay", "a question + 2 notes + **your own idea** · 140–190 words · your opinion with reasons"),
                 ("The 5-paragraph plan", "introduction · note 1 · note 2 · your idea · conclusion (no new ideas)"),
                 ("people or the people?", "**People** need exercise (everybody, in general) · **The people** in my class are friendly (a specific group)"),
                 ("ad / advert / advertisement", "a message that sells a product: *junk food adverts on TV*")],
        vocab=["an advert / an ad (informal) · an advertisement (formal)", "advertise (v) · advertising (n)",
               "junk food", "stay fit and healthy", "a balanced diet", "In my opinion, · Firstly, · In addition, · However, · In conclusion,"],
        grammar=["General idea → **no the**: *Schools should teach…* · *People need…*",
                 "Specific → **the**: *The school near my house…*"],
        examples=["People who eat junk food every day often get ill.", "There are too many adverts for sweets on TV.",
                  "In my opinion, schools should teach teenagers how to cook."],
        mistakes=[],
        tips=["Plan for **5 minutes** before you write: one point + one reason + one example per paragraph."],
        practice=["Model essay in the Exam Booster (p. 56) · plan and first paragraphs of your essay in our Google Doc"],
        pending=[],
        homework=[("Finish the essay 'Schools & healthy living' and type it", "done"),
                  ("Sentences with verbs from boxes 1, 2, 3 (Class 6)", "done")],
    ),
    dict(
        num=8, date="Wed 16 Dec 2026 · online", title="Your essay: 3 wins & 3 fixes · although, despite, whereas",
        status="done",
        learned=[("Your homework", "3 wins (36 / 38 gerund & infinitive patterns · 5 / 5 essay paragraphs · 17 / 22 linkers) and 3 fixes (empathetic · past for finished events · no *the* for general ideas)"),
                 ("Contrast", "**although** + subject + verb · **despite / in spite of** + noun or -ing · **however,** starts a new sentence · **whereas** compares two things"),
                 ("Reading numbers", "140–190 → *from 140 to 190* · *between 140 and 190*"),
                 ("Linkers with a job", "**besides** = además · **therefore** = por lo tanto (a result, not a contrast)")],
        vocab=["besides = además", "therefore = por lo tanto", "despite / in spite of = a pesar de", "whereas = mientras que",
               "mind = me molesta (not 'pensar')", "a place (university) = vacante", "recovery = recuperación",
               "consistent = constante", "empathetic = empático/a", "go home (no 'to')"],
        grammar=["**Although** + subject + verb: *Although I studied a lot, I failed.*",
                 "**Despite** + noun / -ing: *Despite studying a lot, I failed.*",
                 "*Concluding* is an adjective → to finish an essay use **In conclusion,**"],
        examples=["Although I was tired, I finished my essay.", "Despite the rain, we went to the beach.",
                  "I like tea, whereas my sister likes coffee.", "I didn't study. Therefore, I failed the test."],
        mistakes=[("~~I mind helping street dogs~~ (you love it!)", "++I love helping street dogs++", "*mind* = me molesta"),
                  ("~~a vacant in my career~~", "++a place on my degree course++", "false friend: vacante"),
                  ("~~my recuperation~~", "++my recovery++", "false friend: recuperación"),
                  ("~~I advice you~~", "++I advise you++", "advise = verb · advice = noun"),
                  ("~~more constant~~", "++more consistent++", "false friend: constante"),
                  ("~~go to home~~", "++go home++", "no *to* before home")],
        tips=["When you write *although*, check: is there a subject + verb after it? If not, use **despite**."],
        practice=["Your homework feedback · your essay marks · contrast linkers"],
        pending=["Use of English Part 1 (multiple choice) → Class 9", "Kahoot S08 → start of Class 9"],
        homework=[("Correct your essay: fix the words in red in the pictures Pamela sent you", "pend")],
    ),
]

# What is planned for the next class (shown as a "Next class" card). Empty list = no card.
NEXT_CLASS = dict(
    num=9, date="Thu 17 Dec 2026 · online", title="Use of English Part 1 · Speaking Part 3",
    items=["Kahoot: your essay & Part 1 collocations", "Your corrected essay: what you fixed alone",
           "NEW: Use of English Part 1 (multiple choice) · 'Healthy habits start at school'",
           "8 collocations to keep: play a role, take part in, set up, deal with…",
           "NEW: Speaking Part 3 · talk and decide together (suggest, agree, decide)"],
)

# =====================================================================================
# F. MY MISTAKES  (self-test: tap to see the answer). times = how often we've seen it
# =====================================================================================
MISTAKES = [
    dict(w="two people with patient and empty · emotional satisfaction and empty", r="they seem patient and **empathetic** · **empathy**",
         why="*empty* = vacío. Family: **empathy** (n) · **empathetic** (adj) · **empathise** (v).", times=3,
         better="A good doctor is patient and empathetic.", practice="Nurses need a lot of ___ . (empatía)"),
    dict(w="I decide to… · I manage to get… · I offer to buy… · I give up going to the gym since one month", r="I**'ve decided** · I **managed** · I **offered** · I **gave up**… **a month ago**",
         why="It already happened → past simple (or present perfect). Not the present.", times=2,
         better="Last year I managed to get a place at university.", practice="Yesterday I ___ (offer) to help my sister."),
    dict(w="more constant with exercise · a vacant in my career · my recuperation", r="more **consistent** · a **place** on my **degree** course · my **recovery**",
         why="False friends: constante = consistent · vacante = place · carrera = degree · recuperación = recovery.", times=1,
         better="I want to be more consistent with my skincare.", practice="After the operation, her ___ was fast. (recuperación)"),
    dict(w="the schools should give information (schools in general)", r="**schools** should give information",
         why="General idea → no *the*. Same as *people* (everybody) / *the people* (a specific group).", times=2,
         better="Schools should teach teenagers how to cook.", practice="___ people need 8 hours of sleep. (the / –)"),
    dict(w="they can giving · you can not doing", r="they **can give** · you **cannot do**",
         why="can / should / must + base form (no -ing). *cannot* is one word.", times=1,
         better="You cannot study well if you are tired.", practice="Schools can ___ (teach) healthy habits."),
    dict(w="sustainable alimentation · lessons of fisic education", r="**healthy eating / a balanced diet** · **PE (physical education) lessons**",
         why="False friends: *alimentación* = diet / eating · *educación física* = PE.", times=1,
         better="A balanced diet keeps you healthy.", practice="We have ___ lessons twice a week. (sport at school)"),
    dict(w="and they done stay sick · for the students can be good", r="**so that** they do not get ill · **so that** students can feel better",
         why="Purpose with a person + verb → **so that** + subject + verb. (to + verb when there is no new subject)", times=1,
         better="I study every day so that I can pass the exam.", practice="Schools have psychologists ___ students can talk about their problems."),
    dict(w="she was so comprehensive (my teacher)", r="she was very **understanding**",
         why="False friend: *comprensiva* = understanding. *comprehensive* = completo.", times=1,
         better="My mum is very understanding.", practice="A good doctor is patient and ___ ."),
    dict(w="anybody get a habit · anybody have a pretty face · the man have a contusion", r="anybody **gets** · anybody **can have** · the man **has**",
         why="he / she / it / anybody / nobody + verb**-s** (has, gets, wants).", times=3,
         better="Nobody likes being ill.", practice="My mum always ___ (know) what I need."),
    dict(w="not anybody is intelligent", r="**not everybody** is intelligent",
         why="not all people = not everybody. anybody = any person.", times=1,
         better="Not everybody can study medicine.", practice="___ likes pizza, but I do."),
    dict(w="anybody can replace a mother · anybody loves you", r="**nobody** can replace a mother · **nobody** loves you",
         why="nobody = 0 people + positive verb. *anybody* here means 'any person can', the opposite of your idea.", times=2,
         better="Nobody loves you like your own mother.", practice="___ came to class, so the room was empty."),
    dict(w="I had / I might have errors", r="I **made** / I might **make** mistakes",
         why="Collocation: **make** a mistake. *error* is formal.", times=2,
         better="I made a few mistakes, but I learnt a lot.", practice="Yesterday I ___ a lot of mistakes in the test."),
    dict(w="decission · tireing", r="**decision** · **tiring**", why="Spelling: one s · drop the e before -ing (tire → tiring).", times=2,
         better="It was a difficult decision.", practice="The trip was very ___ (tire)."),
    dict(w="I will like a glass of water", r="I **would** like a glass of water",
         why="Polite requests and *-ría* → would. Future and *-ré* → will.", times=2,
         better="I'd like to study abroad one day.", practice="If I had more time, I ___ travel more."),
    dict(w="Isabella could use the correct verbs (about the past)", r="Isabella could **have used** the correct verbs",
         why="Advice about the past → could / should **have + past participle**.", times=2,
         better="I should have studied more for the test.", practice="I ___ (could / prepare) better for the interview."),
    dict(w="a best pronunciation · a best fluently", r="**better** pronunciation · speak **more fluently**",
         why="Comparing with before → better. *pronunciation* has no *a*. fluent (adj) · fluently (adv).", times=2,
         better="My pronunciation is better than last month.", practice="She speaks English ___ (fluent) now."),
    dict(w="medicament · a person irreplaceable person", r="**medicine** · an **irreplaceable person**",
         why="False friend: *medicamento* = medicine. Adjective **before** the noun.", times=2,
         better="She brings me medicine when I'm ill.", practice="She is an ___ (replace) person in my life."),
    dict(w="an advice / advices", r="some advice / a piece of advice",
         why="*advice* is uncountable. advise (verb, /z/) · advice (noun, /s/).", times=1,
         better="My mum gave me some good advice.", practice="Can you give me some ___ (advise)?"),
    dict(w="The first travel that I travel alone", r="The first **trip** I **took** alone",
         why="*trip* = countable noun (a trip). *travel* = verb or uncountable noun.", times=1,
         better="My first trip alone was to Paris.", practice="How was your ___ to Cusco?"),
    dict(w="for have a family", r="**to** have a family",
         why="Why? + verb → **to**. *for* + noun (for my family).", times=1,
         better="I work hard to have a good future.", practice="I'm studying English ___ pass the exam."),
    dict(w="I can be distraction", r="I can **get distracted**",
         why="-ed = how I feel · -ing = the thing: *My phone is distracting.*", times=1,
         better="I get distracted easily when my phone is near.", practice="My phone is a big ___ (distract)."),
    dict(w="I enjoy playing tennis and go to the gym", r="…and **going** to the gym",
         why="enjoy + -ing (both verbs). You said it again on 12 Dec!", times=3,
         better="I enjoy reading and listening to music.", practice="I love ___ (cook) for my family."),
    dict(w="I would like studying abroad", r="I would like **to study** abroad",
         why="would like + **to** + verb.", times=1,
         better="I'd like to work in a hospital.", practice="I would like ___ (visit) London."),
    dict(w="it's a career that takes a lot of time", r="it's a **degree** that takes a long time",
         why="*carrera* (university) = degree · career = your professional life.", times=1,
         better="Medicine is a long degree.", practice="She's doing a ___ in law at university."),
    dict(w="last time I'm drinking chlorophyll", r="**lately I've been drinking** chlorophyll",
         why="*últimamente* = lately + I've been + -ing. *last time* = la última vez.", times=1,
         better="Lately I've been going to bed earlier.", practice="Lately I ___ (study) a lot."),
    dict(w="that's don't guarantee being fit", r="that **doesn't** guarantee…",
         why="it / that / he / she + **doesn't** + verb.", times=1,
         better="Money doesn't guarantee happiness.", practice="It ___ (not / matter)."),
    dict(w="it takes too much money", r="it **costs** a lot of money",
         why="time **takes** · money **costs**. *too much* = more than OK.", times=1,
         better="Studying abroad costs a lot of money.", practice="The course ___ 200 soles."),
    dict(w="I keep healthy, drink 2 litres of water", r="I keep healthy **by drinking** 2 litres of water",
         why="by + -ing = how you do it.", times=1,
         better="I relax by listening to music.", practice="I improved my English ___ (watch) series."),
    dict(w="I think all is a organization", r="I think **it's all about organisation**",
         why="Fixed phrase: it's all about + noun / -ing.", times=1,
         better="Passing exams is all about practice.", practice="Good marks? It's all ___ organisation."),
    dict(w="In the future I studied…", r="In the future I **will study** / I'm **going to** study…",
         why="Future time → future form.", times=1,
         better="Next year I'm going to start university.", practice="Tomorrow I ___ (meet) my friends."),
    dict(w="affront difficulties · take up a decision", r="**face** difficulties · **make** a decision",
         why="False friends: *afrontar* = face · *tomar una decisión* = make a decision.", times=1,
         better="I made a big decision: medicine!", practice="I like to ___ challenges."),
]

# =====================================================================================
# B. VOCABULARY BANK by B2 topic: only words worked in class. Empty list = "nothing yet".
#    (english, spanish, example, collocations)
# =====================================================================================
TOPICS = {
    "Education": [
        ("degree", "carrera universitaria", "Medicine is a long degree.", "do / study for a degree"),
        ("homework (uncountable)", "tarea", "I have a lot of homework today.", "do homework"),
        ("advice (uncountable)", "consejo", "My teacher gave me some good advice.", "give / get / a piece of advice"),
        ("make a mistake", "cometer un error", "I made a few mistakes in the test.", "make a mistake / a decision"),
        ("concentration", "concentración", "My concentration is better in the morning.", "lose concentration"),
        ("get distracted", "distraerse", "I get distracted easily.", "a distraction · distracting"),
        ("go on an exchange", "ir de intercambio", "I went to Paris on an exchange.", "an exchange student"),
    ],
    "Work": [
        ("career", "vida profesional", "She has a successful career in medicine.", "a career in…"),
        ("a medical internship", "prácticas médicas", "I'd like to do a medical internship.", "do an internship"),
        ("organisation", "organización", "It's all about organisation.", "organised / disorganised"),
    ],
    "Health and lifestyle": [
        ("healthy / unhealthy", "saludable / poco saludable", "Studying until 3 a.m. is unhealthy.", "a healthy habit · keep healthy"),
        ("medicine", "medicamento / medicina", "She brings me medicine.", "take medicine"),
        ("go to the gym / work out", "ir al gimnasio / entrenar", "I go to the gym three times a week.", "do exercise"),
        ("a check-up", "un chequeo", "I went to the hospital for a check-up.", "have a check-up"),
        ("tired / tiring", "cansado / agotador", "Tired students have difficulty reading.", "a tiring day"),
    ],
    "Technology": [],
    "Environment": [],
    "Travel and tourism": [
        ("a trip", "un viaje", "How was your trip to Cusco?", "take / go on a trip"),
        ("travel (verb / uncountable)", "viajar / los viajes", "I love travel.", "travel abroad"),
        ("luggage (uncountable)", "equipaje", "I have too much luggage.", "a piece of luggage"),
        ("traveller", "viajero/a", "She's an experienced traveller.", ""),
    ],
    "Relationships": [
        ("irreplaceable", "irreemplazable", "My mother is an irreplaceable person.", ""),
        ("support", "apoyo", "She gives me her unconditional support.", "unconditional support"),
        ("take care of", "cuidar a", "She takes care of me when I'm ill.", ""),
    ],
    "Society and culture": [],
}

# =====================================================================================
# C. GRAMMAR & USE OF ENGLISH
# =====================================================================================
GRAMMAR = [
    ("Future forms", "Class 2", "will = decisions / predictions · going to = plans · present continuous = arrangements",
     "I'm going to study medicine."),
    ("will or would?", "Classes 2–3", "-ré → will · -ría → would · polite requests → would",
     "I would like a glass of water."),
    ("Linkers of contrast", "Classes 2–3", "but (middle) · although (starts the clause) · However, (new sentence + comma)",
     "Although it's expensive, it's worth it."),
    ("could have + past participle", "Class 2", "advice or criticism about the past",
     "I could have prepared better."),
    ("Countable / uncountable", "Class 4", "advice, information, homework, news, travel, luggage: no a, no -s",
     "Can you give me some information?"),
    ("to or for?", "Class 4", "Why? + verb → to · + noun → for · used for + -ing",
     "I went to the pharmacy to buy medicine."),
    ("make or do?", "Class 4", "make = create · do = tasks and activities",
     "I've made a decision."),
    ("Gerunds & infinitives", "Classes 5–6", "verb + -ing (enjoy, avoid, risk, give up) · verb + to (want, refuse, manage, afford, seem) · preposition + -ing",
     "I gave up eating sugar, but I can't afford to stop studying!"),
    ("-ed / -ing adjectives", "Class 6", "-ed = how you feel · -ing = what causes the feeling",
     "I was bored because the class was boring."),
]
GRAMMAR_NEXT = [
    ("nobody · anybody · somebody", "Class 5", "nobody + positive verb · anybody in questions and negatives"),
]
UOE = [
    ("Part 1 · Multiple-choice cloze", "pend", "8 gaps · choose A, B, C or D (collocations, phrasal verbs, linkers)", ""),
    ("Part 2 · Open cloze", "done", "8 gaps · write ONE word (articles, prepositions, linkers, auxiliaries)", "First try 5 / 8 · read the words BEFORE and AFTER the gap: *where* = a place, *because* = a reason."),
    ("Part 3 · Word formation", "done",
     "8 gaps · change the word in CAPITALS",
     "Ask 3 questions: **noun / adjective / verb / adverb? · positive or negative? · singular or plural?** · Check the spelling: one wrong letter = 0."),
    ("Part 4 · Key word transformations", "pend", "6 sentences · 2–5 words · don't change the key word",
     "Seen once in the diagnostic."),
]

# =====================================================================================
# D. SPEAKING
# =====================================================================================
SPEAKING = [
    dict(part="P1", title="Part 1 · Interview", sub="2 minutes · questions about you", status="done",
         status_text="Practised in Classes 1, 3 and in your audio",
         todo=["Answer with **idea + linker + reason + example**",
               "20–30 seconds per answer: not one sentence, not a speech"],
         language=["because…", "but…", "so…", "although…", "For example,…", "Last week…", "That's why…"],
         model="I'm going to study medicine **because** I'm interested in the human body. I know it's a degree that takes a long time, **so** I try to organise my time. **For example**, last week I made a study plan for every day.",
         feedback=[("Your audio 'make it longer' (12 Dec)", "Grammar & Vocabulary 2 · Discourse Management 2 (close to 3) · more range: *while, specifically, lately* ✔"),
                   ("Still", "answers of 9–17 seconds · add YOUR OWN example · finish every sentence (*What I mean is…*)"),
                   ("Fix", "~~playing tennis and go~~ ++and going++ · ~~so comprehensive~~ ++very understanding++ · ~~lately I'm going~~ ++lately I haven't been going++"),
                   ("Your audio (Class 3 homework)", "Grammar & Vocabulary 2/5 · Discourse Management 2/5 (almost 3)"),
                   ("Strength", "a linker in every answer: but, because, so, although"),
                   ("To get 3", "longer answers with an example · enjoy + -ing · would like + to")]),
    dict(part="P2", title="Part 2 · Long turn", sub="2 photos · 1 minute alone", status="pend",
         status_text="First try in Class 5 · practise with the pack",
         todo=["**Compare** the two photos: don't describe every detail",
               "**Answer** the question at the top of the page",
               "Keep talking for the whole minute (don't stop after 20 seconds)",
               "Then answer a short question about your partner's photos (30 seconds)"],
         language=["Both photos show…", "In the first photo…, whereas in the second…", "One big difference is that…",
                   "They look / seem…", "It might be…", "I think … is more important because…"],
         model="**Both photos show** people who need help. **In the first photo** a man has been injured and someone is giving him first aid, **whereas in the second** a tourist seems to be lost and is asking a police officer for directions. **I think** helping the injured man is more important **because** it might be an emergency…",
         practice="Photos: Cambridge B2 First Sample paper 1 · Question: *How important is it to help people in these situations?* · Pack: 3 model answers + cue cards + 6 exercises (Class 5)",
         feedback=[("First try (Class 5)", "Grammar & Vocabulary 2 · Discourse Management 1–2 · Pronunciation 2"),
                   ("Good", "you guessed (*I think the man…*) and linked the photos (*Both…*)"),
                   ("To improve", "COMPARE (*whereas*) + ANSWER the question (*I think … because…*) + present continuous (*is helping*)"),
                   ("Fix", "~~women~~ ++a woman++ · ~~the man have~~ ++the man has++ · ~~help for the people that needs~~ ++help others who need++ · ~~like patient and empty~~ ++seem patient and empathetic++")]),
    dict(part="P3", title="Part 3 · Collaborative task", sub="discuss 5 ideas with your partner", status="pend",
         status_text="Not studied yet", todo=[], language=[], model="", feedback=[]),
    dict(part="P4", title="Part 4 · Discussion", sub="longer opinions on the Part 3 topic", status="pend",
         status_text="Not studied yet", todo=[], language=[], model="", feedback=[]),
]
PARAPHRASE = ["It's a kind of…", "It's similar to…", "It's something you use to / for…",
              "It's a place where…", "It's a person who…", "I'm not sure what it's called, but…"]

# =====================================================================================
# E. WRITING
# =====================================================================================
WRITING_DONE = dict(
    title="Essay 1 · Schools & healthy living (Writing Part 1, 140–190 words)",
    note="Your first real exam task · 208 words",
    scores=[("Diagnostic writing (closed)", "8 → 9 / 20"), ("Essay 1", "9 / 20 · Content 3 · Communicative Achievement 2 · Organisation 2 · Language 2")],
    still=["We fix it together in Class 8, then you write a 2nd draft:",
           "schools (not *the schools*) for a general idea", "can + base form: *they can give*, *you cannot do*",
           "so that + subject + verb: *so that they do not get ill*", "a comma after a linker: *Firstly,* · *For example,*"],
)
WRITING_TYPES = [
    ("Essay", "Part 1 · compulsory", "140–190 words · give your opinion on a topic + 2 given ideas + your own idea",
     "Introduction · Idea 1 · Idea 2 · Your idea · Conclusion"),
    ("Email / Letter", "Part 2 · choice", "140–190 words · reply to someone (formal or informal)",
     "Greeting · Reason for writing · Answer each point · Closing"),
    ("Article", "Part 2 · choice", "140–190 words · interesting for magazine readers", "Title · Hook question · 2–3 paragraphs · Ending"),
    ("Review", "Part 2 · choice", "140–190 words · describe and recommend (film, book, place)", "Title · What it is · Good / bad · Recommendation"),
    ("Report", "Part 2 · choice", "140–190 words · facts and suggestions with headings", "Introduction · Headings · Recommendation"),
]
WRITING_CRITERIA = [
    ("Content", "Did you answer everything in the task?"),
    ("Communicative Achievement", "Is the style right for the reader (formal / informal)?"),
    ("Organisation", "Paragraphs, linkers, a clear order"),
    ("Language", "Grammar and vocabulary: range and accuracy"),
]

# =====================================================================================
# G. HOMEWORK & SELF-STUDY
# =====================================================================================
HOMEWORK = [
    ("Class 8", "Correct your essay: fix the words in red in the pictures Pamela sent you", "pend", "send it back by chat / Google Doc"),
    ("Class 7", "Finish your essay 'Schools & healthy living' and type it in our Google Doc", "done", "9 / 20 · feedback in Class 8 · see Writing"),
    ("Classes 1–4", "Review sheet: read the 8 rules, then do page 2 without looking and check with the key", "pend", "send your answers by chat · see Materials"),
    ("Class 6", "Study guide Gerunds & infinitives: real sentences about YOUR life with verbs from boxes 1, 2 and 3", "done", "38 sentences · the pattern is right in 36! · feedback in Class 8"),
    ("Class 5", "Speaking Part 2 pack: learn Version 2 (cue card), record it + exercises 1–6 + 1 new situation", "pend", "exercises 1, 2, 3, 5 ✔ (feedback in Class 8) · still to send: exercise 4 + 2 audios"),
    ("Holiday · Day 1", "Use of English Part 3 'Studying abroad' + 6 sentences with nobody / anybody / somebody", "done", "Part 3: 2 / 8 (up from 1 / 8) · sentences: nobody / anybody / somebody ✔"),
    ("Holiday · Day 2", "Record 3 Speaking Part 1 answers (20–30 s) + 1 minute Speaking Part 2 (the 2 photos)", "pend", "send 4 audios"),
    ("Holiday · Day 3", "NEW: Use of English Part 2 'Becoming a doctor' + review Kahoot", "pend", "Part 2: 5 / 8 ✔ · Kahoot screenshot still to send"),
    ("Class 4", "Writing 2nd draft: correct your diagnostic writing", "done", "sent 5 Dec · 9 of 16 fixed"),
    ("Class 3", "Record 6 Speaking Part 1 answers with linkers", "done", "marked: see Speaking"),
    ("Class 3", "Chat exercises: error hunt + will / would", "done", "feedback in Class 4"),
    ("Class 2", "Listening Part 1 (official sample paper)", "done", "4 / 8"),
    ("Class 1", "Video comment", "done", ""),
]
# Class materials shown to Fio. "file" = PDF copied to CLASSES/fio/materials/ ; "kahoot" = list of (label, link).
MATERIALS = [
    dict(cls="Class 9", topic="Use of English Part 1 · Speaking Part 3", kahoot="", files=[("Homework · Use of English Part 1 · Volunteering abroad", "S09 - Homework - Use of English Part 1.pdf")]),
    dict(cls="Class 8", topic="Your essay: 3 wins & 3 fixes · although, despite, whereas", kahoot="", files=[]),
    dict(cls="Class 7", topic="Essay (Writing Part 1)", kahoot=[('Kahoot · essay language', 'https://create.kahoot.it/share/s07-14-dec-2026-essay-language/87e2fc33-dcab-4d4a-94cb-bba0261d43e0')],
         files=[("Essay toolkit & plan", "S07 - Essay toolkit & plan.pdf")]),
    dict(cls="Class 6", topic="Gerunds & infinitives", kahoot=[('Kahoot · gerunds & infinitives', 'https://create.kahoot.it/share/s06-gerunds-infinitives/54563e74-f611-47a9-aad3-3ef7de0173cc'), ('Kahoot · ALL the verbs · play alone, no account needed', 'https://kahoot.it/challenge/06671369?challenge-id=0d7512b5-eb55-4ce7-95ba-c919ebe91bf4_1797287690744')],
         files=[("Study guide · gerunds & infinitives", "S06 - Study guide - Gerunds & infinitives.pdf")]),
    dict(cls="Class 5", topic="Speaking Part 2 · helping others", kahoot=[('Kahoot · nobody vs anybody, verb patterns', 'https://create.kahoot.it/share/s05-writing-speaking-feedback-nobody-vs-anybody-verb-patterns/d99c39ff-6c0e-4b36-abc3-7c5fcf26bb41'), ('Kahoot · holiday review · play alone, no account needed', 'https://kahoot.it/challenge/02241142?challenge-id=0d7512b5-eb55-4ce7-95ba-c919ebe91bf4_1797287655995')],
         files=[("Speaking Part 2 pack (3 versions + practice)", "S05 - Speaking P2 pack - Helping others.pdf")]),
    dict(cls="Classes 1–4", topic="Review of your most frequent mistakes", kahoot="",
         files=[("Review sheet · 8 rules + practice + key", "S01-S04 - Review sheet.pdf")]),
    dict(cls="Class 4", topic="to vs for, make vs do, Speaking Part 2", kahoot=[('Kahoot · advice & trips, to vs for, make vs do', 'https://create.kahoot.it/share/s04-advice-trips-to-vs-for-make-vs-do/22b96695-2f5e-4cf5-b7ae-f5c7b7d427b4')], files=[]),
    dict(cls="Class 3", topic="will vs would, word formation", kahoot=[('Kahoot · will vs would, although, word formation', 'https://create.kahoot.it/share/s03-will-vs-would-although-word-formation/4d2a4447-5d20-4ae8-b5a4-bd101357f0b2')], files=[]),
    dict(cls="Class 2", topic="Past & future, linkers, word families", kahoot=[('Kahoot · past & future, linkers, word families', 'https://create.kahoot.it/share/s02-past-future-linkers-word-families/8e404b96-f468-4feb-8b91-03185952b5c4')], files=[]),
    dict(cls="Class 1", topic="Diagnostic", kahoot=[('Kahoot · diagnostic review', 'https://create.kahoot.it/share/s01-diagnostic-review/2587dbad-58c7-4039-af12-6d42350f0db0')], files=[]),
]

SELF_STUDY = [
    "Tap **My mistakes** and test yourself: can you say the correct version before you look?",
    "Learn 5 word families a week: say all the forms aloud",
    "B2 flashcards (ask Pamela for the file): 10 minutes a day",
    "Speak English to yourself for 1 minute a day: describe what you see",
]

# =====================================================================================
# H. PROGRESS: scores come from progress.xlsx. Here only strengths / to improve.
# =====================================================================================
STRENGTHS = ["You use linkers in every speaking answer", "Past tense in your writing is much better",
             "You fixed 9 of 16 writing marks alone"]
TO_IMPROVE = ["Word class in Use of English Part 3", "Longer speaking answers (20–30 seconds)",
              "Spanish traps: degree, lately, costs, medicine"]
