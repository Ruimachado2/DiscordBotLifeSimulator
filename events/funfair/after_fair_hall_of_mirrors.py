# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_hall_of_mirrors [funfair/hall_of_mirrors.py]: find_the_trick on a loss (in 2 to 8 days)
# May book:
#   then_fair_hall_of_mirrors [funfair/then_fair_hall_of_mirrors.py]: look_only_at_the_pavement on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fair_hall_of_mirrors, when "find_the_trick" went badly.

EVENT = {
    "id": "after_fair_hall_of_mirrors",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_hall_of_mirrors",
        "option": "find_the_trick",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Early Reflection",
    "description": "Ever since you went hunting for the trick in the hall of mirrors and wished you hadn't, shop windows have felt odd. This morning your reflection in one **started walking a moment before you did**.",
    "options": [
        {
            "label": "Follow it",
            "description": "See where it's going.",
            "critical_success": "It leads you to a lovely little bakery you'd never noticed, then waits politely for you to catch up.",
            "success": "It takes you the scenic way home. A pleasant walk.",
            "mild_success": "You follow it for a street or two before it goes back to copying you.",
            "mild_failure": "It leads you round the same block three times.",
            "failure": "It walks into a shop you can't afford and looks at you expectantly.",
            "critical_failure": "It strides off round a corner, and you feel lost without it all day.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Have a stern word",
            "description": "Remind it who goes first.",
            "critical_success": "It hangs its head, and from then on it even stands up straighter than you do.",
            "success": "It gets the message and waits its turn.",
            "mild_success": "It waits its turn, with a visible sigh.",
            "mild_failure": "It mouths your words before you say them.",
            "failure": "A queue forms to watch you tell off a window.",
            "critical_failure": "It turns its back on you and nothing will make it turn round.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Look only at the pavement",
            "description": "Give it no audience.",
            "critical_success": "You find a lost earring, three coins and complete peace of mind.",
            "success": "By teatime it has given up and fallen back into line.",
            "mild_success": "It works, though you walk into a bin.",
            "mild_failure": "You catch it showing off in a puddle.",
            "failure": "You miss your turning and end up miles out of your way.",
            "critical_failure": "Every puddle, spoon and kettle now has it waving for attention.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
