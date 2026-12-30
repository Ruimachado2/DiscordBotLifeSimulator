# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_affair_secret_admirer [affairs/after_affair_secret_admirer.py]: bin_it on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Someone has been leaving notes

EVENT = {
    "id": "affair_secret_admirer",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"], "flags": ["-open_relationship"]},
    "weight": 6,
    "title": "The Secret Admirer",
    "description": (
        "A note has turned up in your coat pocket. It says you have lovely elbows, "
        "and that the writer will be by the duck pond at six. {partner} is humming in "
        "the next room."
    ),
    "options": [
        {
            "label": "Go to the duck pond",
            "description": "Just to see who it is.",
            "critical_success": "It's someone enchanting who has thought about your elbows at length. Nobody sees you, not even the ducks.",
            "success": "They're charming, and you agree to meet again. Quietly.",
            "mild_success": "They're nice, if a bit keen on elbows. You agree to another meeting all the same.",
            "mild_failure": "Nobody comes. A duck looks at you with open contempt.",
            "failure": "It's a prank by the pensioners' rambling club, who take photographs.",
            "critical_failure": "You wait by the pond until you fall in it, and squelch home with no story that holds up.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+M"},
            "sets": {"lovers": "+1"},
        },
        {
            "label": "Write back",
            "description": "Paper can't hurt anyone.",
            "critical_success": "Your reply is so good that they turn up in person with flowers, at a safe hour. It's a whole thing now.",
            "success": "The notes keep coming, and soon they're more than notes.",
            "mild_success": "A few letters later, you have a secret on your hands.",
            "mild_failure": "Your reply goes unanswered. Perhaps your handwriting put them off.",
            "failure": "You leave the note in the wrong pocket, and spend an evening explaining elbows.",
            "critical_failure": "You post your reply to the parish newsletter by mistake. It's printed on the front.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"social": "-S", "stress": "+M"},
            "sets": {"lovers": "+1"},
        },
        {
            "label": "Show {partner} the note",
            "description": "Nothing to hide.",
            "critical_success": "{partner} laughs until they cry, then agrees your elbows really are lovely. It's a perfect evening.",
            "success": "You both have a good giggle and feel closer for it.",
            "mild_success": "{partner} is amused, mostly.",
            "mild_failure": "{partner} wants to know why your elbows are on show.",
            "failure": "{partner} is convinced you wrote it yourself to seem popular.",
            "critical_failure": "{partner} goes to the pond alone with a rolling pin. The whole town hears about it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Bin it",
            "description": "And wear long sleeves.",
            "critical_success": "You sleep soundly, smug and entirely blameless.",
            "success": "Into the bin it goes. Life carries on.",
            "mild_success": "You bin it, and think about it only now and then.",
            "mild_failure": "The wind blows it back onto the doormat.",
            "failure": "The admirer takes it badly and tells everyone you're stuck up.",
            "critical_failure": "The admirer leaves a new note every hour for a week. You stop wearing coats.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
