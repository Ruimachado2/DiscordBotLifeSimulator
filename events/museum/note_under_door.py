# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_secret_room [museum/secret_room.py]: knock_first on high success (in 3 to 9 days)
# --- End of story links ---

# A Note Under the Little Door

EVENT = {
    "id": "mus_note_under_door",
    "title": "A Note Under the Little Door",
    "description": "You and whoever is behind the little door agreed to leave each other be. A note has been slid out under it, addressed to you. 'Sorry to break the arrangement,' it says. 'Have you any sugar?'",
    "after": {
        "event": "mus_secret_room",
        "option": "knock_first",
        "outcome": "success",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Slide some sugar under",
            "description": "Lump by lump.",
            "critical_success": "The tin comes back full of old coins and the words 'very neighbourly'.",
            "success": "A polite knock of thanks. You feel you've done well.",
            "mild_success": "The sugar goes. So does the spoon.",
            "mild_failure": "It's the wrong sort of sugar, apparently.",
            "failure": "The bag splits and the museum gets ants.",
            "critical_failure": "All the sugar in the building goes under the door at once, and you're replacing it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Ask who's asking",
            "description": "That is only fair.",
            "critical_success": "The reply is four pages long, charming and tells you where the founder hid his good biscuit tin.",
            "success": "'A neighbour,' it says, in lovely handwriting. You can't argue with that.",
            "mild_success": "'Who's asking who's asking?' it says.",
            "mild_failure": "No reply, just a long hurt silence.",
            "failure": "The note comes back with your spelling corrected.",
            "critical_failure": "The knocking starts again and doesn't stop until closing.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
        },
        {
            "label": "Stick to the arrangement",
            "description": "A deal is a deal.",
            "critical_success": "'Quite right,' says a second note, and there's a toffee with it.",
            "success": "You proudly ignore it.",
            "mild_success": "You ignore it, and feel mean.",
            "mild_failure": "Another note arrives, underlined.",
            "failure": "Seventeen notes. The last one is just 'PLEASE'.",
            "critical_failure": "Nobody polishes the door handle any more, and somehow that's your fault.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
