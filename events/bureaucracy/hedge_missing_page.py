# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_overdue_book_fine [bureaucracy/overdue_book_fine.py]: find_the_book on mild success (in 2 to 6 days)
# --- End of story links ---

# The book went back a page short (mild success on finding it).

EVENT = {
    "id": "hedge_missing_page",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "admin_overdue_book_fine",
        "option": "find_the_book",
        "in_days": [2, 6],
        "outcome": "mild_success",
    },
    "title": "Page Forty-Seven",
    "description": "The library has noticed. **Page forty-seven** of 'Advanced Hedge Law' is the only page that says who owns the hedge at the end of your street, and two households are now at war.",
    "options": [
        {
            "label": "Search for the page",
            "description": "It's somewhere.",
            "critical_success": "You find it, and it says the hedge is yours. So is the old tin of coins under it.",
            "success": "You find it. Both households thank you.",
            "mild_success": "You find most of it.",
            "mild_failure": "You find page forty-six.",
            "failure": "You find a shopping list.",
            "critical_failure": "You find it, and it says the whole hedge is your responsibility, back to 1994.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"neighbours": "+1"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Write a new page",
            "description": "Who'd know?",
            "critical_success": "Your page is so convincing that the council adopts it, and pays you a drafting fee.",
            "success": "Both sides accept it.",
            "mild_success": "One side accepts it.",
            "mild_failure": "The handwriting is questioned.",
            "failure": "It's read out, with laughter.",
            "critical_failure": "Your page accidentally gives the hedge to the geese.",
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Trim the hedge and say nothing",
            "description": "No hedge, no war.",
            "critical_success": "Under all that growth is a bench, and both sides sit on it together.",
            "success": "The war cools.",
            "mild_success": "It cools a little.",
            "mild_failure": "Now they're both cross about the trimming.",
            "failure": "You trim too far.",
            "critical_failure": "You remove the hedge. It was holding up a wall, which you now pay to have rebuilt.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": -160},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "critical_failure": {"neighbours": "-2"},
            },
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
            "critical_failure_effects": {"stress": 20},
        },
    ],
}
