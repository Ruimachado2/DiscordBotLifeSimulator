# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_affair_playing_the_field [affairs/after_affair_playing_the_field.py]: delete_the_apps on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Playing the Field: a single character with too many matches

EVENT = {
    "id": "affair_playing_the_field",
    "weight": 6,
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Playing the Field",
    "description": (
        "Three dating apps, three matches, one weekend. Friday is drinks, Saturday is crazy golf, Sunday is 'a walk', which is either lovely or a trick by a murderer.\n\nAll three of them seem really great. That is the problem."
    ),
    "options": [
        {
            "label": "Date two of them, tell nobody",
            "description": "Two diaries, one phone, zero mistakes allowed.",
            "critical_success": "Both of them fall for you and neither suspects a thing. You're dating one and secretly seeing the other, and somehow sleeping eight hours a night.",
            "success": "You start dating one and keep seeing the other on the side. Neither knows. Your phone is now on silent forever.",
            "mild_success": "It works, just about. You're dating one and seeing the other in secret, and you once nearly called them by the wrong name.",
            "mild_failure": "You mix up the crazy golf and the drinks. Both of them stop replying.",
            "failure": "They turn out to be flatmates. They compare notes. They block you together.",
            "critical_failure": "All three turn up at the crazy golf at once. They get on brilliantly, go for dinner and leave you holding a putter.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+M"},
            "failure_effects": {"happiness": -20, "social": "-S"},
            "sets": {"partner": "dating", "lovers": "+1"},
        },
        {
            "label": "Date two of them, honestly",
            "conduct": "honest",
            "description": "Tell them both about each other. Very modern.",
            "critical_success": "Both of them think it's refreshing. You're dating one, seeing the other, and the three of you have a group chat about brunch.",
            "success": "After an honest talk, both say yes. You're dating one in an open relationship, with the other as your lover.",
            "mild_success": "Both agree, with a few rules and some raised eyebrows. You're in an open relationship and also have a lover.",
            "mild_failure": "Both say they'd rather be the only one, thanks. You end the weekend with nobody.",
            "failure": "Both say no, and one of them gives you a long talk about commitment at the crazy golf.",
            "critical_failure": "Both say no. One of them writes a long angry post about it. Everyone in your town reads it.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"partner": "dating", "lovers": "+1", "flags": ["open_relationship"]},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Pick just one",
            "description": "Go with your heart. Or the one with the dog.",
            "critical_success": "You pick the one with the dog, and the dog picks you too. You're dating, and you've never been happier.",
            "success": "You pick one and cancel the others politely. You're dating now.",
            "mild_success": "You pick one. They're lovely, if a bit obsessed with crazy golf. You're dating.",
            "mild_failure": "You pick one, but they've picked someone else. Back to searching the apps.",
            "failure": "You can't decide, take too long, and all three move on.",
            "critical_failure": "You can't decide, so you flip a coin. It rolls down a drain, along with your love life.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Delete the apps",
            "description": "Too much. Get a houseplant instead.",
            "critical_success": "You delete the apps and spend the weekend with friends. Best weekend in months.",
            "success": "You delete the apps and feel lighter at once.",
            "mild_success": "You delete the apps, then reinstall one, then delete it again. Progress.",
            "mild_failure": "You delete the apps and feel a bit lonely by Sunday.",
            "failure": "You delete the apps and spend Saturday wondering about the one with the dog.",
            "critical_failure": "You delete the apps, then see all three of them out together on Saturday, laughing.",
            "difficulty": "easy",
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "success": "You delete the apps and feel lighter at once. You also delete a photo of {ex} you'd forgotten about.",
                    "mild_failure": "You delete the apps and spend Saturday wondering what {ex} is doing.",
                    "failure": "You delete the apps and spend Saturday looking at {ex}'s profile instead.",
                }
            ],
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
