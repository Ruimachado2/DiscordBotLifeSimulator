# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_comeback_tour [celebrity_encounters/comeback_tour.py]: do_it_sitting_down on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_comeback_tour, when "do_it_sitting_down" went well.

EVENT = {
    "id": "after_celeb_comeback_tour",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_comeback_tour",
        "option": "do_it_sitting_down",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "conditions": {"flags": ["signed_rockstar"]},
    "title": "The Famous Chair",
    "description": "Your sitting-down show went beautifully. Now the fans are less interested in you than in **the chair**. A museum wants it, a furniture firm wants to copy it, and you're still sitting on it.",
    "options": [
        {
            "label": "Sell it to the museum",
            "description": "It's a piece of history.",
            "critical_success": "They pay a fortune, count it out in front of you and put up a plaque with your name, spelled correctly.",
            "success": "A handsome fee, and you can visit it on Sundays.",
            "mild_success": "A modest fee, as it's only a chair.",
            "mild_failure": "They want the cushion free.",
            "failure": "They display it under somebody else's name.",
            "critical_failure": "It gives way at the unveiling and they want their deposit back, and more.",
            "critical_success_effects": {"money": 1200},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Launch your own range",
            "description": "Chairs for rockers of a certain age.",
            "critical_success": "The Encore Recliner, your new armchair, sells out in a week. Your knees and your bank are both delighted.",
            "success": "A tidy little line in chairs. You test every one personally.",
            "mild_success": "They sell, slowly, to people who knew you.",
            "mild_failure": "The first batch arrives with three legs.",
            "failure": "You're left with a shed full of chairs in boxes, still in pieces.",
            "critical_failure": "One folds up with a famous reviewer in it.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Keep the chair",
            "description": "It's yours and it knows your shape.",
            "critical_success": "You write your finest song in it, start to finish, without getting up.",
            "success": "The best naps of your life.",
            "mild_success": "Still comfy, though fans peer through the window.",
            "mild_failure": "A fan tries to sit on your lap to be near it.",
            "failure": "Somebody swaps it for a copy, badly.",
            "critical_failure": "You can't get out of it until the fire brigade arrive.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
