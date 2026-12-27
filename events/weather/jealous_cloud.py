# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_ministry_cloud [weather/ministry_cloud.py]: give_it_a_longer_title on high failure (in 2 to 6 days)
# --- End of story links ---

# The Other Cloud Wants One Too

EVENT = {
    "id": "wx_jealous_cloud",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wx_ministry_cloud",
        "option": "give_it_a_longer_title",
        "outcome": "failure",
        "in_days": [2, 6],
    },
    "once": True,
    "title": "The Other Cloud Wants One Too",
    "description": "A second cloud has arrived, smaller and very cross. It has heard about the other "
    "one's new title and it is not leaving your washing line without something of the "
    "kind.",
    "options": [
        {
            "label": "Invent an even grander one",
            "description": "Field Marshal of the Upper Damp.",
            "critical_success": "It is so overcome that it brings you three days of perfect "
            "sunshine and keeps the others away.",
            "success": "It puffs up, bows and floats off to tell the others.",
            "mild_success": "It takes the title under protest.",
            "mild_failure": "It asks what a Field Marshal does. You don't know.",
            "failure": "The first cloud hears, and it pours.",
            "critical_failure": "Now there are five of them in the garden, all waiting.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give it a job instead",
            "description": "Watering the pots.",
            "critical_success": "It takes to the work so well that the whole street wants to "
            "hire it, through you.",
            "success": "It waters everything gently and forgets all about titles.",
            "mild_success": "It does the front pots only.",
            "mild_failure": "It waters the chair you're sitting on.",
            "failure": "It goes on strike, overhead.",
            "critical_failure": "It washes your tomatoes into the next road.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Stay indoors until it's over",
            "description": "Sulks blow over.",
            "critical_success": "It gets bored in ten minutes and leaves you a rainbow by way of "
            "apology.",
            "success": "It drifts off before lunch.",
            "mild_success": "It drizzles at the letterbox, then goes.",
            "mild_failure": "Your washing stays out.",
            "failure": "It's still there at bedtime, muttering thunder.",
            "critical_failure": "It gets in through the bathroom window.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
