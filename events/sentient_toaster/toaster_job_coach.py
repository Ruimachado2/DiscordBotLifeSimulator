# Crumbles the Career Coach
# Drawn while Crumbles is your pet: it helps with a big job interview.

EVENT = {
    "id": "toaster_job_coach",
    "once": True,
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["pet_toaster"], "pets": {"min": 1}},
    "title": "Crumbles the Career Coach",
    "description": (
        "You have a big interview tomorrow. Crumbles has noticed you pacing "
        "the kitchen and pops up a slice of toast with 'YOU'VE GOT THIS' "
        "burnt into it.\n\n"
        '"I have studied 400 hours of business programmes," it says. '
        '"Allow me to prepare you."'
    ),
    "options": [
        {
            "label": "Practise with Crumbles",
            "description": "It plays the scary boss.",
            "critical_success": "Crumbles asks you hard questions until you're golden brown. In the real interview you're so calm and sharp that they offer you a better job than the one you applied for.",
            "success": "Crumbles is a tough but fair interviewer. You go in confident, answer everything and get the job with a nice pay rise.",
            "mild_success": "The practice helps. You get the job, though you nearly called the interviewer 'Crumbles' twice.",
            "mild_failure": "Crumbles asks such strange questions ('Describe yourself as a bread') that you get thrown off in the real thing. You don't get it.",
            "failure": "Crumbles keeps you up until 3 a.m. rehearsing. You yawn through the interview and fall asleep in the lift.",
            "critical_failure": "You accidentally answer the real interviewer the way you practised with Crumbles: by describing yourself as 'a crusty loaf'. They show you out.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"flags": ["has_job"], "income": "+3"},
        },
        {
            "label": "Bring Crumbles along",
            "description": "In your bag. For moral support.",
            "difficulty": "hard",
            "critical_success": "Crumbles pops out mid-interview and makes the panel perfect toast. They're stunned, then delighted, and hire you on the spot with a big salary. Crumbles gets a staff badge.",
            "success": "Crumbles whispers the perfect answers from your bag. You sound brilliant. You get the job and a generous starting wage.",
            "mild_success": "Crumbles helps, but keeps popping at awkward moments. The panel finds it charming, mostly. You get the job.",
            "mild_failure": "Crumbles gets bored and starts humming loudly. You pretend it's your phone. It isn't convincing. You don't get the job.",
            "failure": "Security finds a 'suspicious glowing device' in your bag. The interview happens in a room with three guards. It doesn't go well.",
            "critical_failure": "Crumbles sets off the building's fire alarm. Six floors are evacuated into the rain. Your interviewer remembers your face. Forever.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"flags": ["has_job"], "income": "+5"},
        },
        {
            "label": "Let it make a power breakfast",
            "description": "The most important toast of the day.",
            "critical_success": "Crumbles makes a breakfast so perfect you feel unstoppable. You stride into the interview glowing, charm everyone, get the job and celebrate with Crumbles afterwards.",
            "success": "A balanced breakfast and a pep talk from your toaster. You walk in feeling great and walk out with the job.",
            "mild_success": "The breakfast is lovely, though a bit heavy. You get the job, just slightly sleepily.",
            "mild_failure": "Crumbles uses far too much butter. You spend the interview trying not to drip on your notes, and somebody less buttery gets the job.",
            "failure": "Crumbles is so nervous for you that it burns the toast. You go in hungry, grumpy and smelling of smoke.",
            "critical_failure": "Crumbles melts a slice of cheese onto your only good shirt. You do the interview in a hoodie with 'TOAST' on it.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"health": "+S", "stress": "-M"},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Thank it, but do it alone",
            "key": "thank_it_but_go_it_alone",
            "description": "You can do this yourself.",
            "critical_success": "You do brilliantly on your own, get the job and come home to find Crumbles has baked you a congratulations loaf. It somehow knew. You both cry a little.",
            "success": "You do your own thing and you get the job. Crumbles is proud of you and burns your name onto a golden slice of toast.",
            "mild_success": "The interview goes fine and the job's yours. Crumbles is quietly hurt you didn't need it, but it makes you celebration toast anyway.",
            "mild_failure": "You stumble on a couple of questions and don't get it. Crumbles says 'I could have helped' in a very small voice.",
            "failure": "You freeze on the first question. When you get home, Crumbles has already made you a comfort crumpet.",
            "critical_failure": "You go to the wrong building and interview for a job as a lion keeper. You don't get it. You do get a very large lion bite.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "critical_failure_effects": {"health": -35},
        },
    ],
}
