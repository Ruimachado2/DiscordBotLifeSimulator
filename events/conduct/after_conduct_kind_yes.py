# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_kind_yes [conduct/kind_too_many.py]: say_no_to_somebody on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_kind_yes, when "say_no_to_somebody" went badly.

EVENT = {
    "id": "after_conduct_kind_yes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_kind_yes",
        "option": "say_no_to_somebody",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_kind"]},
    "title": "No Lessons",
    "description": "Saying no to somebody did not go as easily as you'd hoped. A leaflet has come through the door for an evening class: **'NO, for Beginners'**. First session free. Will you come? Please say yes.",
    "options": [
        {
            "label": "Go to the class",
            "description": "Learn from professionals.",
            "critical_success": "You pass with top marks and say a warm, clear no when the teacher offers you the next course.",
            "success": "You leave able to say 'not today' without fainting.",
            "mild_success": "You can now say no, but only to a chair.",
            "mild_failure": "You agree to help stack the chairs, then to run the class.",
            "failure": "Everyone there is as bad as you. You're all still there at midnight.",
            "critical_failure": "You say yes to buying a share of a holiday flat in the car park.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Say no to the leaflet",
            "description": "Practice starts now.",
            "critical_success": "You tear it up, feel magnificent and have an entire free evening that is all your own.",
            "success": "No. There. A quiet night in.",
            "mild_success": "You say no, then keep the leaflet in case it's upset.",
            "mild_failure": "They send a second one with a sad face.",
            "failure": "The teacher comes round to ask if it was something she said.",
            "critical_failure": "Your sorry note is so long that it turns into a yes.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Keep saying yes",
            "key": "embrace_being_a_yes",
            "description": "Some people are just like this.",
            "critical_success": "You throw yourself into it, and it turns out people will pay a helpful person very nicely.",
            "success": "You do what you like doing and let the rest slide. It works.",
            "mild_success": "A busy, friendly, exhausting week.",
            "mild_failure": "You're double-booked until the spring.",
            "failure": "Four families now call you their uncle.",
            "critical_failure": "Two tortoises and a piano arrive together.",
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"stress": 25},
            "conduct": "kind",
        },
    ],
}
