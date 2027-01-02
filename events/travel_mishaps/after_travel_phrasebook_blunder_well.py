# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_phrasebook_blunder [travel_mishaps/phrasebook_blunder.py]: mime_a_meal on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_phrasebook_blunder, when "mime_a_meal" went well.

EVENT = {
    "id": "after_travel_phrasebook_blunder_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_phrasebook_blunder",
        "option": "mime_a_meal",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Scout From the Mime Guild",
    "description": "Someone at that tiny village restaurant saw you **mime your way to dinner** and has passed your name on. A man in a striped top has arrived at your door.\n\nHe says nothing at all. He holds up a card: MIME GUILD. AUDITION NOW.",
    "options": [
        {
            "label": "Mime your heart out",
            "description": "Do the meal again, bigger.",
            "critical_success": "He weeps silently and signs you up for a paid show on the spot.",
            "success": "He applauds without a sound. You're in.",
            "mild_success": "He mimes 'not bad' and leaves you a badge.",
            "mild_failure": "He mimes a long, slow shrug.",
            "failure": "You get trapped in your own invisible box.",
            "critical_failure": "You mime soup so clumsily that he mimes calling the authorities.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Learn from him",
            "description": "Ask for a lesson. Silently.",
            "critical_success": "By evening you can walk against any wind, and you've never moved so gracefully.",
            "success": "You pick up the rope pull and a fine bow.",
            "mild_success": "You learn one gesture, for 'teapot'.",
            "mild_failure": "He mimes the price of the lesson. You really have to pay it.",
            "failure": "You hurt a muscle doing the invisible ladder.",
            "critical_failure": "He leaves in silent disgust, and your front door gets an invisible lock he won't lift.",
            "effects": {"fitness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Say you've retired",
            "description": "Out loud, which is shocking.",
            "critical_success": "He's so moved that he speaks for the first time in nine years, to wish you well and give you his hat.",
            "success": "He nods solemnly and goes.",
            "mild_success": "He goes, miming heartbreak all down the path.",
            "mild_failure": "He doesn't go. He mimes waiting.",
            "failure": "He silently tells you off on your step for two hours.",
            "critical_failure": "The whole Guild arrives to stare at you, without a word, until bedtime.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
    ],
}
