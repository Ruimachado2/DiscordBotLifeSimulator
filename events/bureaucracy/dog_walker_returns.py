# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_licensed_as_dog [bureaucracy/licensed_as_dog.py]: make_the_council_walk_you on a win (in 4 to 12 days)
# May book:
#   admin_man_with_spaniels [bureaucracy/man_with_spaniels.py]: point_him_to_the_dog_rescue on a big win (in 8 to 18 days)
# --- End of story links ---

# Follows having the council walk you.

EVENT = {
    "id": "admin_dog_walker_returns",
    "stages": ["teen", "young_adult"],
    "after": {
        "event": "admin_licensed_as_dog",
        "option": "make_the_council_walk_you",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "The Man With the Lead",
    "description": "The man from the council is at your door. The paperwork was sorted long ago. 'I know,' he says, turning the lead over in his hands. 'I've just got used to the fresh air.'",
    "options": [
        {
            "label": "Go for a walk, without the lead",
            "description": "Two adults. Perfectly normal.",
            "critical_success": "You walk for miles, he tells you everything, and he finds a banknote in his old coat that he insists is yours.",
            "success": "A lovely long walk. You both feel better for it.",
            "mild_success": "A short walk and a lot of weather talk.",
            "mild_failure": "He keeps stopping to let you sniff things. Old habits.",
            "failure": "He calls you a good one in front of people you know.",
            "critical_failure": "He throws a stick without thinking, and you fetch it without thinking.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Point him to the dog rescue",
            "description": "They need walkers.",
            "critical_success": "He takes on seven spaniels and sends you a photo every week. He's a new man.",
            "success": "He goes to ask. The lead has a future.",
            "mild_success": "He says he'll think about it.",
            "mild_failure": "He says dogs don't chat.",
            "failure": "The rescue has you on file too, and there's an awkward moment.",
            "critical_failure": "They take you in by mistake and he has to sign you out.",
            "effects": {"social": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you're fully human now",
            "description": "With documents.",
            "critical_success": "He reads them, shakes your hand and gives you the lead as a souvenir.",
            "success": "He nods bravely and goes.",
            "mild_success": "He goes, looking back twice.",
            "mild_failure": "He asks to see your thumbs again.",
            "failure": "He cries on the step and you have to fetch tissues. You do fetch them.",
            "critical_failure": "He files an appeal against your humanity.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
