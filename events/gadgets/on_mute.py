# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_on_mute [gadgets/after_tech_on_mute.py]: turn_your_camera_off on a loss (in 2 to 8 days)
# --- End of story links ---

# You're on Mute

EVENT = {
    "id": "tech_on_mute",
    "stages": ["young_adult", "adult", "senior"],
    "title": "You're on Mute",
    "description": (
        "Nineteen faces on a video call about the village hall roof, and all of them are "
        "mouthing that you're on mute. You have pressed every button."
    ),
    "options": [
        {
            "label": "Mime your whole point",
            "description": "Big gestures.",
            "critical_success": "Your mime of a leaking roof is so moving that the funds are raised on the spot.",
            "success": "They understand the main idea. Your plan is agreed.",
            "mild_success": "They think you're voting yes. You'll take it.",
            "mild_failure": "They think you're ordering a pizza.",
            "failure": "The notes of the meeting say your hand signals were 'aggressive'.",
            "critical_failure": "You're unmuted halfway through a remark about the chairman.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Read the settings",
            "description": "All of them.",
            "critical_success": "You unmute yourself and everyone else's problems too, and are hailed as a wizard.",
            "success": "Found it. You're audible and very smug.",
            "mild_success": "You unmute just as the meeting ends, and get a goodbye in.",
            "mild_failure": "You turn yourself into a potato and can't turn back.",
            "failure": "You leave the meeting by accident, four times.",
            "critical_failure": "You end the call for everyone and the roof is put off for a year.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Turn your camera off",
            "description": "Quietly become a black square.",
            "critical_success": "You have a lovely lie down and are later praised for your thoughtful silence.",
            "success": "Peace. Nobody misses you and you feel great.",
            "mild_success": "A restful hour, apart from someone calling your name once.",
            "mild_failure": "You've been volunteered for the roof committee in your absence.",
            "failure": "The camera wasn't off.",
            "critical_failure": "The camera wasn't off, the sound was on, and you were singing.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
