# The Job Interview
# A job interview, while slowly coming apart at the seams.

EVENT = {
    "id": "zombie_job_interview",
    "forms": ["zombie"],
    "stages": ["young_adult", "adult"],
    "title": "The Job Interview",
    "description": (
        "You've got an interview for a job at an insurance company. You "
        "have a smart suit, a firm handshake and, as of this morning, a "
        "slightly loose left ear.\n\n"
        "The panel of three smiles. 'So,' says the one in the middle, "
        "'where do you see yourself in five years?'"
    ),
    "options": [
        {
            "label": "Give a confident, honest answer",
            "conduct": "honest",
            "description": "'Still here. Probably in more pieces.'",
            "critical_success": "The panel loves your honesty. You get the job, a company car and a desk away from the window, which suits you perfectly.",
            "success": "You get the job. They say you have 'real staying power'.",
            "mild_success": "They offer you a trial week. Your ear stays on for most of it.",
            "mild_failure": "Your ear falls into your glass of water mid-answer. You carry on. They take notes.",
            "failure": "Your handshake is so firm you leave a finger behind. They post it back with a rejection letter.",
            "critical_failure": "You lose your ear, forget what you were saying and drop your lower jaw, in that order. The interview ends early.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "'I've been dead on paper before,' you say. 'This is just more thorough.' You get the job. They say you have real staying power.",
                    "critical_success": "You show them the old 'legally dead' certificate to prove you have always been like this. They promote you before you sit down.",
                    "failure": "They check the records, find you were already dead once, and post your finger back with a rejection letter.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M", "health": -15},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Tape everything down first",
            "description": "A quick trip to the toilets with a roll of tape.",
            "critical_success": "Your taping is so neat they assume it's a bold fashion choice. You get the job and start a trend.",
            "success": "Tightly taped and confident, you do the interview easily and get the job. Everything stays on.",
            "mild_success": "It holds, mostly. You creak a bit when you nod, but they give you the job.",
            "mild_failure": "You tape your hand to the door handle on the way in. You do the interview from the doorway.",
            "failure": "The tape unpeels during your best answer. With a long, loud ripping sound.",
            "critical_failure": "You use parcel tape and get stuck to the chair. They have to roll you out of the building.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["has_job"], "income": "+2"},
        },
        {
            "label": "Moan softly and see what happens",
            "description": "It works on other zombies.",
            "critical_success": "One of the panel is a zombie too. He moans back. You're hired on the spot, with a pension.",
            "success": "The panel is unsettled, but they hire you anyway. They're afraid not to.",
            "mild_success": "They think you're an actor who never stops acting and hire you, mostly for the office Christmas play.",
            "mild_failure": "They offer you a glass of water and a leaflet about mental health. It's thoughtful, at least.",
            "failure": "They press the panic button. Security walks you out. Slowly, because you can't go fast.",
            "critical_failure": "Security arrives with a fire extinguisher, a mop and a cricket bat. You lose an arm in the lift.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "money": "+M"},
            "failure_effects": {"health": -25, "social": "-M"},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Skip it and go back to bed",
            "description": "Who needs a job? You don't even need food. Well, not normal food.",
            "critical_success": "You have the best nap of your undead life. In the afternoon, you find a twenty-pound note in your shoe.",
            "success": "A lovely lie-in. You don't miss a thing, least of all the interview.",
            "mild_success": "A nice rest, but your mum rings to ask how the interview went. Awkward.",
            "mild_failure": "You fall asleep with your head at a funny angle. It stays at that angle.",
            "failure": "You wake up and a bit of you is still in bed while the rest is on the floor.",
            "critical_failure": "You sleep for three days. You wake up with a pigeon nesting in your hair and the job gone to your rival.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": 20},
        },
    ],
}
