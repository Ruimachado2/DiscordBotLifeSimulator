# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_crab_in_charge [seaside/crab_in_charge.py]: swear on a win (in 2 to 5 days)
# --- End of story links ---

# The Crab Calls In a Favour

EVENT = {
    "id": "sea_crab_favour",
    "title": "A Favour for the Rock Pool",
    "after": {
        "event": "sea_crab_in_charge",
        "option": "swear",
        "outcome": "win",
        "in_days": [2, 5],
    },
    "description": (
        "A wet envelope arrives, sealed with seaweed. Your oath to the crab in the bottle cap is being "
        "called upon: a rival limpet has risen, and your presence is required."
    ),
    "options": [
        {
            "label": "March on the limpet",
            "description": "With a teaspoon.",
            "critical_success": "You prise the pretender loose in one move. The grateful crab presents you with a sunken coin hoard.",
            "success": "The limpet yields. Order returns to the pool.",
            "mild_success": "You shift it a little. It counts, apparently.",
            "mild_failure": "Limpets are very good at staying where they are.",
            "failure": "You bend the spoon and are sent home in disgrace.",
            "critical_failure": "The limpet attaches to you. It takes a week and some warm water.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Broker a peace",
            "description": "Surely there's room for both.",
            "critical_success": "Your treaty holds. The pool names a whole crevice after you.",
            "success": "They agree to rule on alternate tides.",
            "mild_success": "A truce until Thursday.",
            "mild_failure": "The limpet will not come to the table, or move at all.",
            "failure": "The crab feels betrayed and shows you its back.",
            "critical_failure": "Both sides declare war on you, very slowly.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Send your regrets",
            "description": "You have a prior engagement on dry land.",
            "critical_success": "Your letter is so moving that the limpet resigns on reading it.",
            "success": "The crab understands. A shell arrives, no hard feelings.",
            "mild_success": "The crab understands, but has made a note.",
            "mild_failure": "No reply. Your socks have felt damp ever since.",
            "failure": "A delegation of shrimps arrives to express disappointment.",
            "critical_failure": "You wake with sand in the bed and seaweed on the door.",
            "effects": {"stress": "-S"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "critical_failure_effects": {"stress": "+M"},
        },
    ],
}
