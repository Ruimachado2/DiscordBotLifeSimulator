# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_tea_temperature_ring [inventions/tea_temperature_ring.py]: drink_it_now on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows invent_tea_temperature_ring, when "drink_it_now" went badly.

EVENT = {
    "id": "after_invent_tea_temperature_ring",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_tea_temperature_ring",
        "option": "drink_it_now",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Ring Says I Told You So",
    "description": "You ignored your tea ring and got scalded for it. Since then it has become unbearable. It now **glows red at everything**, including your bath, your soup and your opinions.",
    "options": [
        {
            "label": "Apologise to the ring",
            "description": "Admit it knew best",
            "critical_success": "The ring turns a warm, forgiving green and has not been wrong about anything since.",
            "success": "A short apology. It goes back to tea only.",
            "mild_success": "It accepts, but makes its sad noise once a day.",
            "mild_failure": "It wants a better apology.",
            "failure": "You say sorry to it on the bus and people move away.",
            "critical_failure": "It doesn't accept, and glows red at your every word until bedtime.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Reset it",
            "key": "recalibrate_it",
            "description": "Out with the tiny screwdriver",
            "critical_success": "Now it spots the perfect moment for anything. A tea merchant pays for the secret.",
            "success": "Fixed. It is calm and green again.",
            "mild_success": "It works on tea, though it now flashes at cheese.",
            "mild_failure": "It's now red for cold things too.",
            "failure": "A tiny spring goes into your eye.",
            "critical_failure": "It heats up so much that it melts a hole in the table.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Put it in the drawer",
            "description": "Drink by guesswork like everyone else",
            "critical_success": "Freedom. Your next cup is perfect, by instinct alone.",
            "success": "Peace and ordinary tea.",
            "mild_success": "You miss it, a little.",
            "mild_failure": "It makes its sad noise from inside the drawer.",
            "failure": "You scald yourself again without it.",
            "critical_failure": "It sets off the loud sad noise at three in the morning and you break the drawer getting to it.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
