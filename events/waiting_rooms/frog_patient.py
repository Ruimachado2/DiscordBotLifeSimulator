# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_frog_invitation [waiting_rooms/frog_invitation.py]: keep_it_company on a win (in 4 to 10 days)
# --- End of story links ---

# The Frog Before You

EVENT = {
    "id": "wait_frog_patient",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Frog Before You",
    "description": "The only other patient is a frog with a ticket one ahead of yours. It has its own little cushion and seems to be a regular.",
    "options": [
        {
            "label": "Let it have its turn",
            "description": "A queue is a queue.",
            "critical_success": "The frog tells the doctor about you. You're treated like a very important person and given a damp certificate.",
            "success": "The frog nods its thanks. Word gets round the pond.",
            "mild_success": "The frog takes a long time, but waves on the way out.",
            "mild_failure": "The frog has a list of complaints. A long one.",
            "failure": "The frog books a double appointment and yours is cancelled.",
            "critical_failure": "The frog is admitted, and you're asked to carry it to the duck pond in your best hat.",
            "effects": {"happiness": "+S"},
            "sets": {
                "rep": {
                    "frogs": "+1",
                }
            },
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "wait_frog_patient", "option": "sneak_in_first"}]
                    },
                    "success": "It remembers you pushing in. It takes its turn with enormous dignity, and lets the matter drop.",
                    "failure": "It remembers you pushing in last time, and takes every minute it can.",
                },
            ],
        },
        {
            "label": "Sneak in first",
            "description": "It's a frog. Surely.",
            "critical_success": "The doctor admits she was dreading the frog. You get extra time and a lolly.",
            "success": "You're in and out before it can hop.",
            "mild_success": "You're in, but hear a disappointed croak through the door.",
            "mild_failure": "The doctor sends you out until you apologise to the patient.",
            "failure": "By the time you get home there are frogs on the step, with placards.",
            "critical_failure": "The frogs hold a vote about you. You lose.",
            "checks": {"fitness": 1},
            "effects": {"health": "+M"},
            "difficulty": "hard",
            "sets": {
                "rep": {
                    "frogs": "-1",
                }
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-2",
                }
            },
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Keep it company",
            "description": "Ask what brings it in.",
            "critical_success": "It's just lonely. You've made its month, and it teaches you to sit perfectly still.",
            "success": "A nice chat about damp. Time flies.",
            "mild_success": "It shows you the trouble, which you'd rather not have seen.",
            "mild_failure": "You talk about France, where people eat frogs, and it takes offence.",
            "failure": "It bursts into tears, and then so does the receptionist.",
            "critical_failure": "It decides you're its closest family, and the forms take all day.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {
                "rep": {
                    "frogs": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                }
            },
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "wait_frog_invitation", "outcome": "win"}]
                    },
                    "success": "Your friend from the pond shuffles up on its cushion. A nice chat about damp.",
                    "failure": "It's your friend from the pond, having a very bad week. It bursts into tears, and so does the receptionist.",
                },
            ],
        },
    ],
}
