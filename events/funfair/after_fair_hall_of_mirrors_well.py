# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_hall_of_mirrors [funfair/hall_of_mirrors.py]: find_the_trick on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fair_hall_of_mirrors, when "find_the_trick" went well.

EVENT = {
    "id": "after_fair_hall_of_mirrors_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_hall_of_mirrors",
        "option": "find_the_trick",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Trick Finder",
    "description": "You went poking about to find out why that mirror waved first, and the funfair remembers your sharp eyes. The owner asks you to look at **the ghost train**, where something is giving out free boiled sweets.",
    "options": [
        {
            "label": "Ride it with a torch",
            "description": "Catch the culprit in the act.",
            "critical_success": "You find a kindly skeleton with a paper bag. The owner pays you well and the skeleton gives you the sweets.",
            "success": "It's a loose lever on a sweet machine. A tidy fee.",
            "mild_success": "You think it's the lever. Mostly.",
            "mild_failure": "You see nothing and get a sweet in the ear.",
            "failure": "Your torch dies in the middle.",
            "critical_failure": "You grab a wire, stop the whole ride and pay for the repair.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Pose as a skeleton",
            "description": "Dress up and watch secretly in the dark.",
            "critical_success": "Your disguise is so good that the culprit confides everything, and the fair hires you for the weekend.",
            "success": "You crack it, and have great fun frightening people.",
            "mild_success": "You learn a bit between screams.",
            "mild_failure": "A child hits you with a candyfloss stick.",
            "failure": "You're stuck in the coffin till closing.",
            "critical_failure": "You frighten the owner, who drops the takings and holds you to blame.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15, "health": "-XS"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Eat the evidence",
            "description": "Sit at the exit with the sweets.",
            "critical_success": "A very fine boiled sweet. In the wrapper is a lucky coin.",
            "success": "Free sweets and no effort.",
            "mild_success": "A bit sticky, a bit pleasant.",
            "mild_failure": "It sticks your teeth together for the evening.",
            "failure": "A tooth complains.",
            "critical_failure": "A filling comes out with the toffee and the dentist is not free.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
