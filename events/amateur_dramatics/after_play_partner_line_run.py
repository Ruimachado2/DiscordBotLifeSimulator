# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_partner_line_run [amateur_dramatics/partner_line_run.py]: mumble_it_through on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows play_partner_line_run, when "mumble_it_through" went badly.

EVENT = {
    "id": "after_play_partner_line_run",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "play_partner_line_run",
        "option": "mumble_it_through",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Dress Rehearsal",
    "description": "You mumbled through your lines at home, and they didn't go in properly. Tonight is the dress rehearsal, and the director has announced that **the duke's big speech** will be done with no script.",
    "options": [
        {
            "label": "Make it up",
            "description": "Speak from the heart, loudly.",
            "critical_success": "The duke you make up is better than the real one. The playwright's society asks to keep your version.",
            "success": "Nobody notices a thing, except that it's shorter.",
            "mild_success": "You get to the end by saying old words like 'forsooth' a lot.",
            "mild_failure": "You drift into the words of an advert for gravy.",
            "failure": "The rest of the cast stops and stares until you do too.",
            "critical_failure": "You accuse the wrong character of treason and the whole plot collapses.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Stay up and learn it",
            "description": "Coffee and hard work.",
            "critical_success": "You know every word, everybody else's included, and feed them their lines like a hero.",
            "success": "Word perfect. You're tired and enormously proud.",
            "mild_success": "You know the first half beautifully.",
            "mild_failure": "You learn it, and lose it the moment the lights come up.",
            "failure": "You nod off and arrive for the last scene with creases on your face.",
            "critical_failure": "You learn the wrong play.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 20, "health": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Hide lines in your costume",
            "description": "A speech up each sleeve.",
            "critical_success": "You consult your cuffs so gracefully that the director makes it part of the character.",
            "success": "You read the lot off your big lace collar without any trouble.",
            "mild_success": "You manage, with some strange staring at your wrist.",
            "mild_failure": "The sleeves are in the wrong order.",
            "failure": "The ink has run all over your lace.",
            "critical_failure": "The notes drop out and the director reads them aloud, plus your shopping list.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
