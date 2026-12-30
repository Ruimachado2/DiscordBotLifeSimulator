# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_lodger_alliance [demon/after_demon_lodger_alliance.py]: start_charging_them_both_rent on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Pib and the goose lodger join forces.

EVENT = {
    "id": "demon_lodger_alliance",
    "faction": "geese",
    "title": "The Lodgers Have Had a Meeting",
    "description": "Pib and the goose are sitting side by side at your table with a list. Neither pays rent. They've agreed this gives them rights, and they'd like to discuss the bathroom.",
    "weight": 3,
    "conditions": {
        "flags": ["demon_haunting", "goose_lodger"],
    },
    "options": [
        {
            "label": "Set them against each other",
            "description": "Which of them ate the last biscuit?",
            "critical_failure": "They see straight through it and vote you off the sofa for good.",
            "failure": "They compare notes and present you with a longer list.",
            "mild_failure": "They squabble all night, loudly, in your room.",
            "mild_success": "They fall out over the remote. The goose moves out in a huff and Pib keeps the list, and the remote.",
            "success": "Pib says one thing about geese too many. The goose packs its suitcase and goes.",
            "critical_success": "The row is so magnificent that the goose leaves for ever, and Pib applauds you for it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-goose_lodger"],
            },
        },
        {
            "label": "Negotiate like a grown-up",
            "description": "A rota. With stickers.",
            "critical_failure": "You somehow agree to sleep in the bath.",
            "failure": "They want the big room, the good towels and Sundays.",
            "mild_failure": "The meeting runs five hours and agrees on a date for another meeting.",
            "mild_success": "You agree a rota. Nobody follows it, but it's quieter.",
            "success": "A fair deal is struck, and the house is almost peaceful.",
            "critical_success": "They're so impressed that they do the washing up, both of them, without being asked.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Start charging them both rent",
            "description": "Cash, or it's the doorstep.",
            "critical_failure": "They send you a bill for their company, and it's enormous.",
            "failure": "Pib pays in Monopoly money. The goose pays in feathers.",
            "mild_failure": "They promise to pay on the thirty-first of February.",
            "mild_success": "You get a few coins and a very dirty look.",
            "success": "They pay up, grumbling.",
            "critical_success": "Pib conjures a month in advance, and the goose is shamed into matching it.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "money": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
