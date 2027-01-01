# Stuck to the Ceiling
# Spider powers turn up at the worst moment: halfway through an exam.

EVENT = {
    "id": "spider_ceiling_exam",
    "conditions": {"flags": ["spider_powers"]},
    "stages": ["teen", "young_adult"],
    "weight": 1.5,
    "title": "Stuck to the Ceiling",
    "description": (
        "Forty minutes into your maths resit, you stretch, yawn and somehow end "
        "up stuck to the ceiling of the sports hall. Your pencil is still "
        "in your hand.\n\n"
        "The invigilator has not looked up yet. He is very absorbed in a "
        "crossword."
    ),
    "options": [
        {
            "label": "Finish the exam upside down",
            "description": "The paper is on the desk. You have excellent eyesight now.",
            "critical_success": "You read the paper from the ceiling, work it all out in your head and float down to write perfect answers. Top marks and a new personal best for dangling.",
            "success": "You squint down at the paper, memorise the questions and drop back in time to scribble the lot. Not bad at all.",
            "mild_success": "You finish, but all your sevens are upside down. The examiner gives you the benefit of the doubt on most of them.",
            "mild_failure": "The blood rushes to your head and you answer the questions for the wrong paper. Your essay on volcanoes is, apparently, very good.",
            "failure": "You drop off the ceiling onto the desk of the cleverest candidate in the hall. Both of you fail.",
            "critical_failure": "You fall, bounce off the invigilator, ruin his crossword and land in the bin. You are banned from the sports hall forever.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "health": "-S"},
        },
        {
            "label": "Crawl quietly to the door",
            "description": "Across the ceiling, like a very nervous chandelier.",
            "critical_success": "You glide across the ceiling, out the door and back in through a window, looking as if you'd just been to the loo. Nobody suspects a thing.",
            "success": "You make it out unseen and sit the exam later, claiming a nosebleed. Clean getaway.",
            "mild_success": "You get out, but a bit of web stays on the light fitting. The caretaker spends a week trying to work out what it is.",
            "mild_failure": "A latecomer spots you and points. You leave very fast. The rumour is that a ghost sat your exam.",
            "failure": "You get stuck to the fire alarm. The whole building ends up outside in the rain.",
            "critical_failure": "You crawl straight into the ceiling fan. It spins you faster and faster, then lets go. You leave the hall by a high window, and the exam carries on under strict silence.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "spider_web_laundry"}]},
                    "success": "Weeks of dodging next door's net curtain have made you very quiet. You slip out and sit the exam later.",
                    "failure": "You leave a strand of silk across the fire alarm. The whole hall ends up outside in the rain.",
                }
            ],
            "deadly": "Met a ceiling fan while revising",
        },
        {
            "label": "Cough loudly to get help",
            "description": "Somebody will have a ladder.",
            "critical_success": "The caretaker arrives with a ladder, a biscuit and total discretion. He says he's seen stranger things in this job.",
            "success": "A kind examiner gets you down and says nothing. Your exam gets a fresh start in the library.",
            "mild_success": "You get down eventually. The invigilator writes 'ceiling' on the incident form and leaves it at that.",
            "mild_failure": "Everyone looks up at once. You claim it's a dare. You get a written warning for 'climbing'.",
            "failure": "Your cough wakes the invigilator, who screams, which makes everyone else scream. You come down with the fire brigade.",
            "critical_failure": "The fire brigade has to cut you off the ceiling, along with a large square of ceiling. You take it home on your back.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Pretend you meant to do that",
            "conduct": "shifty",
            "description": "Confidence is everything.",
            "critical_success": "You announce it's a protest about exam stress. The whole hall applauds and the chief examiner agrees to longer breaks.",
            "success": "You wave at everyone like it's a stunt. People talk about it for weeks. You're a legend.",
            "mild_success": "Half the hall thinks you're brilliant, half thinks you're a weirdo. Both halves remember your name.",
            "mild_failure": "Nobody believes you, and the invigilator takes your paper away. You stay up there out of pride until the bell.",
            "failure": "You lose grip mid-wave and land on your bottom. Nobody claps.",
            "critical_failure": "You do a celebratory backflip off the ceiling and land in the chief examiner's lap. It is her birthday. You did not know.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "health": -15},
        },
    ],
}
