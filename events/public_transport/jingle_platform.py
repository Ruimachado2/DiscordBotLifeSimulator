# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_hold_music_composer [weird_jobs/hold_music_composer.py]: write_a_jingle_with_a_catchy_hook on a win (in 8 to 20 days)
# --- End of story links ---

# Your Jingle at the Station

EVENT = {
    "id": "bus_jingle_platform",
    "after": {
        "event": "job_hold_music_composer",
        "option": "write_a_jingle_with_a_catchy_hook",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "once": True,
    "title": "Your Jingle at the Station",
    "description": "You're waiting for a train when the tune you wrote for the gas company starts up over the speakers, before every delay. There have been nine delays. A man beside you is humming it through gritted teeth.",
    "options": [
        {
            "label": "Own up proudly",
            "description": "'That's one of mine.'",
            "critical_success": "The platform cheers. The railway buys the tune properly and pays handsomely.",
            "success": "The railway sends you a fee for using it, and an apology.",
            "mild_success": "A lady asks for your autograph on a timetable.",
            "mild_failure": "Nobody believes you.",
            "failure": "The man stops humming and starts explaining.",
            "critical_failure": "They believe you completely, and blame you for all nine delays.",
            "effects": {"happiness": "+M", "money": "+S"},
            "difficulty": "hard",
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Hum along",
            "description": "Admire it from the inside.",
            "critical_success": "The whole platform joins in harmony and the train arrives early, out of respect.",
            "success": "It's still a good tune. You feel rather pleased.",
            "mild_success": "You hum it slightly wrong, which hurts.",
            "mild_failure": "It won't leave your head until bedtime.",
            "failure": "You hum it into a stranger's ear.",
            "critical_failure": "You hum it for three days and can't be taken anywhere.",
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Walk to the far end",
            "description": "Where there's no speaker.",
            "critical_success": "At the far end you find a bench, silence and the only punctual train in the county.",
            "success": "Peace, apart from a pigeon.",
            "mild_success": "The far end has a speaker too, a quieter one.",
            "mild_failure": "You miss the train from down there.",
            "failure": "The tune follows you, speaker by speaker.",
            "critical_failure": "You walk off the end of the platform into the nettles.",
            "effects": {"stress": "-M", "fitness": "+XS"},
            "difficulty": "easy",
        },
    ],
}
