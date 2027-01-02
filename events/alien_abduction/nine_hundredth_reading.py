# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_library_book_club [alien_abduction/library_book_club.py]: pick_the_next_book_yourself on high success (in 6 to 14 days)
# --- End of story links ---

# The Nine Hundredth Reading

EVENT = {
    "id": "alien_nine_hundredth_reading",
    "title": "The Nine Hundredth Reading",
    "description": "The grey members of your book club have finished the gentle mystery you chose. Nine hundred times. They know who did it and they're still worried about the vicar.",
    "after": {
        "event": "alien_library_book_club",
        "option": "pick_the_next_book_yourself",
        "outcome": "success",
        "in_days": [
            6,
            14,
        ],
    },
    "stages": ["adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Offer them the sequel",
            "description": "There are eleven.",
            "critical_success": "They weep. In thanks, a small fortune in library tokens and one perfectly good gold bar appear on your step. The gold bar sells for a lovely sum.",
            "success": "Joy. They bring you a cake that only moves a little.",
            "mild_success": "They'll take it, but they're nervous.",
            "mild_failure": "The vicar isn't in it. There is uproar.",
            "failure": "You've given away the ending.",
            "critical_failure": "They start the sequel aloud, in your front room, for all nine hundred.",
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "social": 1,
            },
            "critical_success_effects": {"money": 500},
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Lead a proper discussion",
            "description": "What did it all mean?",
            "critical_success": "The discussion is so fine that the village hall is named after it for an afternoon.",
            "success": "You all see the book differently now.",
            "mild_success": "Good points, mostly about the vicar.",
            "mild_failure": "They want to know what a vicar is, again.",
            "failure": "You can't remember the plot. They can.",
            "critical_failure": "They find out that you never finished it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Suggest a walk instead",
            "description": "Fresh air.",
            "critical_success": "The walk is so like chapter three that they're overcome, and carry you home in triumph.",
            "success": "A lovely stroll, with only a little pointing at churches.",
            "mild_success": "They walk, reading.",
            "mild_failure": "Their books get wet in the rain.",
            "failure": "One of them arrests a gardener.",
            "critical_failure": "They search the whole parish for clues until the police get involved.",
            "difficulty": "easy",
            "effects": {
                "fitness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
