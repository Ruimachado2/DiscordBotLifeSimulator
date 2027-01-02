# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_hut_second_note [seaside/hut_second_note.py]: go_and_have_the_word on a loss (in 3 to 10 days)
# --- End of story links ---

# The Matter of the Shingle

EVENT = {
    "id": "sea_shingle_dispute",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "The Matter of the Shingle",
    "after": {
        "event": "sea_hut_second_note",
        "option": "go_and_have_the_word",
        "outcome": "loss",
        "in_days": [3, 10],
    },
    "description": "Since your talk with the neighbours at Hut 12 went badly, a line of pebbles has appeared on the sand between the huts. This morning it was a foot nearer yours.",
    "options": [
        {
            "label": "Move it back at dawn",
            "description": "Pebble by pebble.",
            "critical_success": "You move it back so neatly that the Hut 12 neighbours doubt their own memory and put the kettle on for you.",
            "success": "The line is restored. Nothing is said.",
            "mild_success": "You get it most of the way before the sun is up.",
            "mild_failure": "The Hut 12 neighbours are already there, in deckchairs, watching.",
            "failure": "You put your back out on a big one.",
            "critical_failure": "You've moved it into Hut 14's space, and now there are two disputes.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Take round a peace pie",
            "description": "Fish, obviously.",
            "critical_success": "They're so moved that the pebbles are made into a shared path, and you're paid back for the pie twice over.",
            "success": "Peace over pie. The line is kicked away.",
            "mild_success": "They keep the dish and stay a bit cross.",
            "mild_failure": "A gull gets the pie on the way.",
            "failure": "The Hut 12 neighbours don't eat fish and think you're being rude on purpose.",
            "critical_failure": "The pie makes them ill, and now the whole row of huts is angry with you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Let them have the foot",
            "description": "It's only shingle.",
            "critical_success": "Your calm unsettles them so much that they give back two feet and an ice cream.",
            "success": "You move your chair and enjoy the view.",
            "mild_success": "You pretend not to mind.",
            "mild_failure": "The line moves again.",
            "failure": "They put a flag on it.",
            "critical_failure": "By August you're sitting in the doorway.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
