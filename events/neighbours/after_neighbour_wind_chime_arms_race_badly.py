# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_wind_chime_arms_race [neighbours/wind_chime_arms_race.py]: stay_neutral_and_hang_a_spoon on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_wind_chime_arms_race, when "stay_neutral_and_hang_a_spoon" went badly.

EVENT = {
    "id": "after_neighbour_wind_chime_arms_race_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_wind_chime_arms_race",
        "option": "stay_neutral_and_hang_a_spoon",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Spoon Question",
    "description": "Your **neutral spoon** did nothing to calm the chime war. A postcard of a spoon has been pushed under your door from each side, and both want to know whose you are.",
    "options": [
        {
            "label": "Hold peace talks",
            "description": "On your bare porch",
            "critical_success": "Over biscuits both sides agree to take everything down but one small chime, and they toast you.",
            "success": "A workable truce: chimes off after nine.",
            "mild_success": "They agree to fewer chimes and keep the gong.",
            "mild_failure": "They arrive carrying chimes and talk over them.",
            "failure": "The talks end with a cowbell solo.",
            "critical_failure": "The gong is struck indoors to make a point and your window loses.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Build the biggest chime",
            "description": "End it by winning it",
            "critical_success": "Your saucepan carillon plays something so lovely that both sides surrender and listen.",
            "success": "It's magnificent. They take theirs down in defeat.",
            "mild_success": "It's loud. So, now, is everyone's.",
            "mild_failure": "It only clanks.",
            "failure": "The wind gets up and nobody sleeps, you least of all.",
            "critical_failure": "It falls on your head at midnight with one enormous, final BONG. The whole street agrees that you won.",
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
            "deadly": "Flattened at midnight by their own wind chime",
        },
        {
            "label": "Buy earplugs",
            "description": "Let them get on with it",
            "critical_success": "You sleep so soundly that you miss the war ending, and wake to a thank-you card for staying out of it.",
            "success": "Blessed, spongy silence.",
            "mild_success": "You can still feel the gong.",
            "mild_failure": "You miss your own alarm.",
            "failure": "One gets stuck and needs a nurse's tweezers.",
            "critical_failure": "Both sides read the earplugs as a declaration and aim everything at your bedroom.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_lost": {"success": "-XS", "mild_success": "-XS"},
        },
    ],
}
