# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_car_park_spiral [daredevils/after_dare_car_park_spiral.py]: make_a_proper_film on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_car_park_spiral, when "make_a_proper_film" went well.

EVENT = {
    "id": "then_dare_car_park_spiral",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_car_park_spiral",
        "option": "make_a_proper_film",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Safety Film",
    "description": "Your **film of the car park spiral** turned out really well. The council has seen it, and would like you to make something just like it, except about wearing helmets.",
    "options": [
        {
            "label": "Make it thrilling",
            "description": "Slow motion. Drums.",
            "critical_success": "It's the first safety film anyone has asked to see twice. There's a fee, a certificate and a very proud helmet.",
            "success": "They love it, and pay up.",
            "mild_success": "It's good, though the drums drown the message.",
            "mild_failure": "It makes helmets look optional.",
            "failure": "The council calls it alarming.",
            "critical_failure": "A rider copies your stunt mid-shoot and you're left to explain.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Star your friends",
            "description": "Let them have their moment.",
            "critical_success": "They're naturals. The first showing is full of joy and everyone has a helmet on.",
            "success": "A happy shoot and a decent film.",
            "mild_success": "Lots of giggling takes.",
            "mild_failure": "Nobody can remember their line.",
            "failure": "The helmets are all two sizes too big.",
            "critical_failure": "The shoot ends in a row about who gets the shiny one.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Turn it down",
            "description": "Nobody can tell art what to do.",
            "critical_success": "Your stand is so admired that a film club offers you your own night.",
            "success": "You keep your weekends.",
            "mild_success": "They ask twice more.",
            "mild_failure": "The council makes it with a clipboard and it's dreadful, and they blame you.",
            "failure": "They use your old footage with a red cross on it.",
            "critical_failure": "The riders think you've turned your back on them.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
