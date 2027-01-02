# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_astronaut_night_bus [celebrity_encounters/astronaut_night_bus.py]: ask_for_her_autograph on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_astronaut_night_bus, when "ask_for_her_autograph" went badly.

EVENT = {
    "id": "after_celeb_astronaut_night_bus_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_astronaut_night_bus",
        "option": "ask_for_her_autograph",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "A Proper Autograph",
    "description": "Your go at getting Commander Penelope Starling's autograph went badly. She's tracked you down: she **owes you a neat one**, if you'll help test her heat shield.",
    "options": [
        {
            "label": "Hold the blowtorch",
            "description": "For science",
            "critical_success": "The biscuit tin survives the heat. She signs the burnt lid with a big swirl and a collector pays a fortune for it.",
            "success": "It holds. You get a beautiful signature.",
            "mild_success": "It mostly holds. The signature is a bit toasted.",
            "mild_failure": "The tin flies off into the canal.",
            "failure": "You burn a sleeve a little.",
            "critical_failure": "The garage fills with smoke and the bowling alley sends you the bill.",
            "critical_success_effects": {"money": 800},
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Bring her chips",
            "description": "Engineers must eat",
            "critical_success": "Over chips, she tells you everything about space and writes you a page-long dedication.",
            "success": "A fine evening and a clear signature, at last.",
            "mild_success": "She signs it in vinegar.",
            "mild_failure": "She's too busy with a spanner to stop.",
            "failure": "A seagull takes both bags of chips.",
            "critical_failure": "You leave the chips on the rocket and they weld themselves to it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_success": "-XS", "success": "-XS"},
        },
        {
            "label": "Sit in the spare rocket seat",
            "key": "sit_in_the_spare_seat",
            "description": "Just to try it",
            "critical_success": "It fits you like a glove. She pins a mission badge on you and declares you reserve crew.",
            "success": "You make whooshing noises. She joins in.",
            "mild_success": "It's snug. Leaving takes a while.",
            "mild_failure": "The seat is a biscuit barrel and you're stuck in it.",
            "failure": "You press something and the roof falls off.",
            "critical_failure": "You sit on the launch button and go nine feet up, then down through the workbench.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "critical_failure_effects": {"health": -35},
        },
    ],
}
