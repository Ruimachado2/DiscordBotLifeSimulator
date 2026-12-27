# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thimbledown_queens_tenth [thimbledown/queens_tenth.py]: offer_her_a_tour_instead on a win (in 3 to 8 days)
# --- End of story links ---

# The Whole Court Would Like a Tour

EVENT = {
    "id": "thimbledown_queens_second_tour",
    "forms": ["miniature"],
    "place": "thimbledown",
    "after": {
        "event": "thimbledown_queens_tenth",
        "option": "offer_her_a_tour_instead",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "The Whole Court Would Like a Tour",
    "description": "The ant queen enjoyed herself so much that she has sent word: she is coming back, "
    "with her court. All four hundred of it. The mayor has taken off his bottle top to "
    "fan himself.",
    "options": [
        {
            "label": "Guide all four hundred",
            "description": "Stick held high.",
            "critical_success": "Not one is lost. The court pays for the privilege in buttons "
            "and the mayor gives you his second-best bottle top.",
            "success": "A grand tour. The ants file past the thimble with real feeling.",
            "mild_success": "You lose a dozen in the gift shop.",
            "mild_failure": "They march faster than you can talk.",
            "failure": "The court finds the pantry.",
            "critical_failure": "You're carried off by your own tour party and set down three "
            "gardens away.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Lay on a picnic",
            "description": "Feed them before they help themselves.",
            "critical_success": "The queen declares it the finest crumb of her reign and leaves "
            "a heap of buttons under her plate.",
            "success": "Everybody is full and nothing is missing.",
            "mild_success": "There is just enough, cut very small.",
            "mild_failure": "You run out at the second hundred.",
            "failure": "They eat the tablecloth.",
            "critical_failure": "They eat the picnic, the table and the mayor's lunch for a week.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "critical_success_sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Put up a sign saying closed",
            "description": "For cleaning.",
            "critical_success": "The queen respects a closed sign above all things, and sends a "
            "present anyway.",
            "success": "They turn round in an orderly fashion.",
            "mild_success": "They wait politely for a very long time.",
            "mild_failure": "A scout reads the back of the sign, which says welcome.",
            "failure": "They come in to help with the cleaning.",
            "critical_failure": "They eat the sign, then carry on.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
