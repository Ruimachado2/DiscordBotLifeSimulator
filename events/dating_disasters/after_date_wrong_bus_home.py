# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_wrong_bus_home [dating_disasters/wrong_bus_home.py]: pretend_you_live_in_the_next_village on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows date_wrong_bus_home, when "pretend_you_live_in_the_next_village" went badly.

EVENT = {
    "id": "after_date_wrong_bus_home",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_wrong_bus_home",
        "option": "pretend_you_live_in_the_next_village",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "A Village You Don't Live In",
    "description": "You once claimed, on a late bus, to **live in a village you don't**, and it did not go smoothly. Now a parish newsletter has found its way to you, from a village of that very name. Someone has you down to judge the jam on Saturday.",
    "options": [
        {
            "label": "Judge the jam",
            "description": "You're a local now. Act like one.",
            "critical_success": "You judge with such wisdom that the village makes you a real honorary resident, with a hamper.",
            "success": "You praise every jar and are asked back next year.",
            "mild_success": "You get through it, though you call the green 'the square' twice.",
            "mild_failure": "You pick the shop-bought one.",
            "failure": "They ask which lane you live on and you invent one with a duck in it.",
            "critical_failure": "A jam maker finds you out, and you're chased to the bus stop with teaspoons.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Confess by post",
            "description": "Tell them the truth.",
            "critical_success": "They're so charmed by your letter that they invite you anyway, as a visitor, with cake.",
            "success": "They thank you for your honesty and cross you off kindly.",
            "mild_success": "They cross you off, with a slightly stiff note.",
            "mild_failure": "They don't believe you and ask why you're moving away.",
            "failure": "Your letter is printed under 'Local Resident in Denial'.",
            "critical_failure": "They hold a farewell party for you and you feel you have to attend.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Ignore it",
            "description": "What newsletter?",
            "critical_success": "The jam contest is called off for wasps, and nobody ever finds out.",
            "success": "They find another judge and forget all about you.",
            "mild_success": "A second newsletter comes, and then they give up.",
            "mild_failure": "You feel guilty about the jam all weekend.",
            "failure": "A group from the village takes nine jars to the address they have, which is a field.",
            "critical_failure": "The group finds where you really live, and brings the jam.",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
