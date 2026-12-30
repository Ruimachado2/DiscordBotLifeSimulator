# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_reporter_expenses [cast/after_cast_reporter_expenses.py]: offer_him_a_better_story on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gary investigates the councillor.

EVENT = {
    "id": "cast_reporter_expenses",
    "title": "The Expenses",
    "description": "{reporter} has your expenses claim and a highlighter. He would like to talk about the line that says 'sundry ducks'.",
    "weight": 2,
    "conditions": {
        "flags": ["elected_councillor"],
        "cast": {
            "reporter": "met",
        },
    },
    "options": [
        {
            "label": "Show him the receipts",
            "description": "All of them.",
            "critical_failure": "The receipts are for a different duck.",
            "failure": "Half are missing. The headline writes itself.",
            "mild_failure": "He prints the dullest one, large.",
            "mild_success": "It all adds up, roughly.",
            "success": "Spotless. He has to write about something else.",
            "critical_success": "He's so impressed that he prints a glowing profile.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+M",
            },
        },
        {
            "label": "Offer him a better story",
            "description": "Look over there.",
            "critical_failure": "Your better story is worse, and also about you.",
            "failure": "He sees straight through it.",
            "mild_failure": "He takes both stories.",
            "mild_success": "He bites.",
            "success": "He runs off after it, delighted.",
            "critical_success": "It's the scoop of the year and he owes you one.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
        },
    ],
}
