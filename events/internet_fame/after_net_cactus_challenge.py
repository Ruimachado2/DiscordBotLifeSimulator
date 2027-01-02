# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_cactus_challenge [internet_fame/cactus_challenge.py]: make_a_video_telling_people_to_stop on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_cactus_challenge, when "make_a_video_telling_people_to_stop" went badly.

EVENT = {
    "id": "after_net_cactus_challenge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_cactus_challenge",
        "option": "make_a_video_telling_people_to_stop",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Out of Cacti",
    "description": "Your video asking people to stop hugging cacti went very wrong indeed. Now the garden centre has a queue round the car park and the manager says **this is your doing**.",
    "options": [
        {
            "label": "Help run the queue",
            "description": "Put it right, one customer at a time",
            "critical_success": "You talk the whole queue into buying geraniums. The manager is so grateful that he pays you.",
            "success": "You send half of them home with something soft.",
            "mild_success": "You manage the queue, mostly by standing in front of it.",
            "mild_failure": "They want selfies with you and a cactus.",
            "failure": "The queue starts chanting your own words back at you.",
            "critical_failure": "The crowd surges, a shelf of pots goes over and you're asked to pay.",
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Film a new video",
            "description": "Try again, with a better script",
            "critical_success": "It's funny, kind and everywhere. The craze dies overnight and a sponsor pays you.",
            "success": "This one works. People put their cacti down.",
            "mild_success": "It helps a bit, mainly with people over sixty.",
            "mild_failure": "Nobody gets past the first three seconds.",
            "failure": "Someone adds a cactus to your face again.",
            "critical_failure": "You gesture too widely and end up on film doing the challenge yourself, straight into the biggest cactus.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Go quiet online",
            "description": "It will soon be forgotten",
            "critical_success": "A week away from screens does you wonders. When you look back, it's all about hats.",
            "success": "You sleep well and nobody misses the drama.",
            "mild_success": "Peaceful, though you keep checking.",
            "mild_failure": "Your silence is screenshotted.",
            "failure": "People post videos asking where you've gone, while hugging cacti.",
            "critical_failure": "A cactus arrives in the post with your name on, and you open it in the dark.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
    ],
}
