# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_pennywhistle_results [waiting_rooms/pennywhistle_results.py]: deliver_it_to_the_right_person on a big win (in 5 to 14 days)
# --- End of story links ---

# Pennywhistle At Home

EVENT = {
    "id": "wait_pennywhistle_tea",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Pennywhistle At Home",
    "after": {
        "event": "wait_pennywhistle_results",
        "option": "deliver_it_to_the_right_person",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "description": "A card in shaky capitals invites you to Pennywhistle's birthday. 'To the one who brought my results,' it says. 'There will be jelly.'",
    "options": [
        {
            "label": "Go and make a speech",
            "description": "You barely know them.",
            "critical_success": "Your speech is so warm that the whole Pennywhistle family adopts you for birthdays, and they hand you an envelope.",
            "success": "A few kind words and a great cheer. The jelly is excellent.",
            "mild_success": "It goes well, though you get the age wrong.",
            "mild_failure": "You mention the results, which were private.",
            "failure": "You call Pennywhistle by your own name.",
            "critical_failure": "You read out the results. All of them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Take a present and sit quietly",
            "description": "Bath salts are a safe choice.",
            "critical_success": "It's exactly what they wanted. You're sent home with half the cake.",
            "success": "A nice, quiet hour with jelly.",
            "mild_success": "The present is put with three identical ones.",
            "mild_failure": "The present is what they gave somebody else last year.",
            "failure": "You sit on the trifle.",
            "critical_failure": "You sit in Pennywhistle's dead uncle's chair and the room goes silent.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Send your regards",
            "description": "You've done enough.",
            "critical_success": "A slice of cake arrives by hand, with a note of undying thanks.",
            "success": "A polite reply. Everyone is satisfied.",
            "mild_success": "They say they'll save you some jelly.",
            "mild_failure": "The jelly comes by post.",
            "failure": "They ask whether you're ill, and suggest your surgery.",
            "critical_failure": "Pennywhistle brings the party to your door.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
