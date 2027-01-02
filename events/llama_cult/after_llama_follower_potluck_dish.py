# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_follower_potluck_dish [llama_cult/follower_potluck_dish.py]: sneak_in_something_spectacular on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_follower_potluck_dish, when "sneak_in_something_spectacular" went badly.

EVENT = {
    "id": "after_llama_follower_potluck_dish",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["llama_follower"],
    },
    "after": {
        "event": "llama_follower_potluck_dish",
        "option": "sneak_in_something_spectacular",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Humility Lesson",
    "description": "The hall has not recovered from your spectacular potluck dish. A kindly elder has arrived with a beige cardigan and a leaflet to give you a **private lesson in being ordinary**.",
    "options": [
        {
            "label": "Take it to heart",
            "description": "Be as plain as you can",
            "critical_success": "You are so wonderfully boring that the elder has to sit down. You've never felt so rested.",
            "success": "You pass with a modest nod.",
            "mild_success": "You pass, apart from your socks, which have a stripe.",
            "mild_failure": "You're too keen. Keenness is flashy.",
            "failure": "You ask if there's a certificate.",
            "critical_failure": "You do so well that you boast about it, and have to start again for a week.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "critical_failure": {"cult": "-1"},
            },
        },
        {
            "label": "Defend flavour",
            "description": "A bit of spice never hurt",
            "critical_success": "The elder tries a bite, weeps quietly and buys your recipe in the strictest secrecy.",
            "success": "He hears you out and admits paprika has its place.",
            "mild_success": "He agrees, but only if nobody's watching.",
            "mild_failure": "He reads you the leaflet, slowly, both sides.",
            "failure": "He writes you down as 'too showy'.",
            "critical_failure": "Your demonstration catches light and takes the leaflet and a tea towel with it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"failure": {"cult": "-1"}, "critical_failure": {"cult": "-2"}},
        },
        {
            "label": "Pretend to be out",
            "description": "Lights off, behind the sofa",
            "critical_success": "He leaves a very plain cake on the step, and it's the best thing you've eaten all week.",
            "success": "He goes away without finding out.",
            "mild_success": "He goes, but leaves the cardigan for you to wear.",
            "mild_failure": "He waits on the step, humming.",
            "failure": "You sneeze behind the sofa.",
            "critical_failure": "Bartholomew is with him, and looks straight in at the window.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "standing": {"failure": {"cult": "-1"}, "critical_failure": {"cult": "-1"}},
        },
    ],
}
