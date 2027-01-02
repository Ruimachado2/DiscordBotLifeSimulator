# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_old_flame [twilight/old_flame.py]: go_and_make_peace, write_back_instead on a win (in 6 to 15 days)
# --- End of story links ---

# Some weeks after the café: the ex takes the invitation to keep in touch seriously.

EVENT = {
    "id": "twilight_ex_for_tea",
    "stages": ["senior"],
    "once": True,
    "conditions": {"cast": {"ex": "met"}},
    "after": [
        {
            "event": "twilight_old_flame",
            "option": "go_and_make_peace",
            "outcome": "win",
            "in_days": [6, 15],
        },
        {
            "event": "twilight_old_flame",
            "option": "write_back_instead",
            "outcome": "win",
            "in_days": [6, 15],
        },
    ],
    "title": "{ex} Comes for Tea",
    "description": "{ex} is on your doorstep with a tin of shortbread and a carrier bag. In the bag is everything of yours they've kept since you split up, including one slipper. They are still cross about a toaster.",
    "options": [
        {
            "label": "Go through the bag together",
            "description": "Every last sock.",
            "critical_success": "Under the slipper is a photo of the two of you, very young and laughing. You both need a long minute and more shortbread.",
            "success": "Each thing comes with a story, and you each remember it wrong in your own favour. A lovely afternoon.",
            "mild_success": "It's mostly nice, until the matter of the lamp.",
            "mild_failure": "You argue about who bought the salad spinner.",
            "failure": "The bag contains a letter you wish you hadn't sent. {ex} reads it aloud.",
            "critical_failure": "The argument about the caravan starts again, with evidence.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"cast": {"ex": "+2"}},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Play cards until the shortbread runs out",
            "description": "No talk of the past. Only rummy.",
            "critical_success": "Neither of you keeps score, which for you two is a miracle. Same time next week.",
            "success": "A gentle, silly game. You only cheat once each.",
            "mild_success": "You win, and there is a short silence you remember well.",
            "mild_failure": "They cheat exactly the way they used to.",
            "failure": "You argue about scores all the way back to the year you met.",
            "critical_failure": "The table goes over. So does the tea. So does the peace.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"cast": {"ex": "+1"}},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Ask for the other slipper",
            "description": "First things first.",
            "critical_success": "They had it all along, on their own mantelpiece. Neither of you says what that means. You wear both.",
            "success": "The other slipper appears next week, by post, with a kind note.",
            "mild_success": "They think it's in a shed. They've had several sheds.",
            "mild_failure": "'What other slipper?' they say, not meeting your eye.",
            "failure": "The slipper, it turns out, went to a dog. There have been several dogs.",
            "critical_failure": "They say you took it. You did. It's on your foot.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
        },
        {
            "label": "Say you're just on your way out",
            "description": "In your dressing gown.",
            "critical_success": "{ex} laughs and laughs. 'You always did that,' they say, leave the shortbread and go. Oddly perfect.",
            "success": "They leave the bag and the tin, and you eat the tin's contents in peace.",
            "mild_success": "You have to walk round the block in your dressing gown to prove it.",
            "mild_failure": "They wait in the car.",
            "failure": "They come with you. Out. In your dressing gown.",
            "critical_failure": "They see you watching telly through the window, and say so to everyone.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
    ],
}
