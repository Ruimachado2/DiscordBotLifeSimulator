# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_gutter_man [public_transport/gutter_man.py]: join_the_phone_call on a win (in 6 to 15 days)
# --- End of story links ---

# Uproar in the Quiet Carriage

EVENT = {
    "id": "bus_quiet_carriage",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Uproar in the Quiet Carriage",
    "description": "You have found a seat in the quiet carriage. Across the aisle, a man is eating crisps one at a time, with a speakerphone call about his gutters.\n\nThe whole carriage is looking at you, as if you were elected.",
    "options": [
        {
            "label": "Point at the sign",
            "description": "Silently, but firmly.",
            "critical_success": "He reads it, turns scarlet and hands you the rest of the crisps. The carriage carries you off at your stop, shoulder high, in silence.",
            "success": "He hangs up. An old lady presses a mint into your hand without a word.",
            "mild_success": "He lowers his voice. The crisps carry on.",
            "mild_failure": "He reads the sign aloud to the person on the phone, and they discuss it.",
            "failure": "He turns the speaker up so you can hear the gutter man's side.",
            "critical_failure": "He is the chairman of the railway. You are escorted to the noisy carriage, which has a choir.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Join the phone call",
            "description": "You have views on gutters.",
            "critical_success": "You solve the gutter problem entirely. He is so moved that he books you as a consultant on the spot.",
            "success": "Your advice is sound. All three of you agree it's the leaves.",
            "mild_success": "You learn more about downpipes than you wished to.",
            "mild_failure": "They ask you to hold while they discuss you.",
            "failure": "You recommend something that pulls the whole gutter down. They have your name.",
            "critical_failure": "The carriage turns on all of you as one. You are shushed by forty people at once.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "intelligence": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Stare out of the window and seethe",
            "description": "The traditional way.",
            "critical_success": "You seethe so calmly that you reach a new plane of peace and spot a fox doing tai chi.",
            "success": "The hedges soothe you. You barely hear the last three crisps.",
            "mild_success": "You seethe at a medium heat all the way home.",
            "mild_failure": "You catch his reflection, chewing.",
            "failure": "You compose a speech and deliver none of it. It's still going round at bedtime.",
            "critical_failure": "You miss your stop through sheer fury and end up somewhere with one bench.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
    ],
}
