# Work (an activity: players pick it with /activity)

EVENT = {
    "id": "activity_job",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    # Creatures that live outside money (zombies) and frogs don't job hunt.
    "forms": ["human", "werewolf", "vampire"],
    "title": "Work",
    "description": "The bills won't pay themselves. Time to do something about work.",
    "options": [
        {
            "label": "Look for a job",
            "description": "Print a CV, put on a smart top and smile at strangers.",
            "critical_success": "Three places want you, so you pick the one with free biscuits and a nice manager. You start tomorrow, and they're delighted.",
            "success": 'You land a job on the spot. The manager says you have "a good energy". You start tomorrow.',
            "mild_success": "You get a job, though the interviewer called you by the wrong name throughout. You've decided to answer to it.",
            "mild_failure": "You hand out twenty CVs. Nineteen go in the bin and the twentieth gets a coffee stain. Nobody calls back.",
            "failure": "Every interview asks for five years' experience. You have five years of watching cooking shows. No job.",
            "critical_failure": 'You accidentally reply-all to the whole company with "hope this one\'s less boring than my last job". No job, and a small amount of fame.',
            "conditions": {"flags": ["-has_job"]},
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["has_job"], "income": 6},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You land a job on the spot. The manager spots the degree on your form, says 'ooh' and gives you the chair with arms. You start tomorrow.",
                    "mild_success": "You get a job. Nobody asks about the degree, and you decide not to bring up the goose.",
                    "failure": "Every interview asks for five years' experience. You have a degree and a very good story about a goose. No job.",
                },
            ],
        },
        {
            "label": "Ask for a pay rise",
            "description": "Knock on the boss's door with a list of achievements.",
            "critical_success": "Your boss is so impressed by your list that they give you a raise and a nicer chair, and ask you to train the new starters.",
            "success": 'Your boss nods slowly, says "fair enough" and gives you a raise. You walk out a little taller.',
            "mild_success": 'You get a small raise and a long speech about "the current climate". You take the raise and nod through the climate.',
            "mild_failure": 'Your boss says they\'ll "look into it". They look into it the way you look into your gym bag: never.',
            "failure": "Your boss laughs, then realises you were serious, then laughs again, more quietly. No raise.",
            "critical_failure": "You knock on the wrong door and ask the cleaner for a raise. They're very kind about it. Your boss heard everything.",
            "conditions": {"flags": ["has_job"], "income": {"max": 14}},
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "text_variants": [
                {
                    "conditions": {"flags": ["course_certificate"]},
                    "success": "You slide your evening course certificate across the desk, gold sticker up. Your boss says 'fair enough' and gives you a raise.",
                    "mild_success": "The certificate gets you a small raise and a long look at the gold sticker.",
                    "failure": "Your boss reads your certificate, peels the gold sticker off to see if it's real, and laughs. No raise.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_boss_favourite",
                                "outcome": "win",
                                "option": "ask_to_learn_something",
                            },
                        ],
                    },
                    "success": "You bring up what you learnt over a week of lunches with a boss. Your boss is impressed and signs off a raise.",
                    "failure": "You mention your week of training lunches. 'Lunches,' says your boss, thinking you want one. No raise.",
                },
            ],
        },
        {
            "label": "Hunt for a better job",
            "description": "Secret interviews on your lunch break. Very thrilling.",
            "critical_success": "A rival company headhunts you with a big salary, a window seat and a welcome cake with your face on it. You hand in your notice with a grin.",
            "success": "You ace a secret interview and land a better-paid job. Your old boss looks genuinely sad, which is nice.",
            "mild_success": "You get the better job, though the new office is in a car park and the lifts play pan pipes. The pay is better, though.",
            "mild_failure": "You sneak out for an interview and come back to find your boss sitting at your desk. Neither of you mentions it. No new job.",
            "failure": 'The interview panel asks you to describe yourself as a vegetable. You say "leek" and can\'t explain why. No new job.',
            "critical_failure": "You leave your CV on the office printer. It's for a job at your boss's best friend's company. Everybody knows now. No new job.",
            "conditions": {"flags": ["has_job"], "income": {"max": 12}},
            "difficulty": "hard",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["has_job"], "income": "+4"},
            "text_variants": [
                {
                    "conditions": {"flags": ["has_henchperson"]},
                    "success": "{hench} drives you to the secret interview and waits with the engine running. You ace it and land a better-paid job.",
                    "mild_success": "You get the better job. {hench} has already tried the new office chairs and reports back that they're fine.",
                    "failure": "{hench} offers to 'have a word' with the interview panel, within their hearing. No new job.",
                },
            ],
        },
    ],
}
