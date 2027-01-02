# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_unicycle_roundabout [daredevils/unicycle_roundabout.py]: practise_in_the_car_park_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_unicycle_roundabout, when "practise_in_the_car_park_first" went badly.

EVENT = {
    "id": "after_dare_unicycle_roundabout_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_unicycle_roundabout",
        "option": "practise_in_the_car_park_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Man Wants His Van Back",
    "description": "Your unicycle practice in the car park went badly. The man from the pub has come to collect, but says **you're so close** and offers one more lesson.",
    "options": [
        {
            "label": "Take the lesson",
            "description": "Padding everywhere",
            "critical_success": "Something clicks. You sail round the car park juggling your hat, and passers-by fill it.",
            "success": "A whole wobbly loop without falling.",
            "mild_success": "Ten yards. He cheers as though it's a lap.",
            "mild_failure": "He can't ride it either.",
            "failure": "You fly off the seat at high speed.",
            "critical_failure": "You roll into his van and leave a dent you have to pay for.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Hand it back",
            "description": "With dignity",
            "critical_success": "He's so pleased to see it whole that he buys you supper and calls you a philosopher.",
            "success": "Done. Your feet stay where they belong.",
            "mild_success": "He takes it, looking let down.",
            "mild_failure": "The wheel's bent and he notices.",
            "failure": "He tells the pub you were too scared.",
            "critical_failure": "It rolls off down the hill on its own and you're billed for the chase.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer to manage him",
            "description": "You'll do the talking",
            "critical_success": "Your clever talking draws a crowd and the hat overflows, split your way.",
            "success": "A tidy sum from a few tricks.",
            "mild_success": "A few coins, mostly buttons.",
            "mild_failure": "He falls off and blames the management.",
            "failure": "The crowd wants to see you ride.",
            "critical_failure": "A crowd wants its money back and you're holding the hat.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
