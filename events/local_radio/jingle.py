# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   radio_jingle_earworm [local_radio/jingle_earworm.py]: write_a_banger on a win (in 2 to 4 days)
# --- End of story links ---

# Sing Us a Jingle

EVENT = {
    "id": "radio_jingle",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Sing Us a Jingle",
    "description": "The station's jingle has worn out. They want a new one by Friday, and they've heard you hum in the queue at the post office.",
    "options": [
        {
            "label": "Write a hit tune",
            "key": "write_a_banger",
            "description": "Three notes, unforgettable.",
            "critical_success": "It's so catchy that the whole county hums it, and a pie firm buys it off you.",
            "success": "They love it. You hear yourself every half hour and feel enormous.",
            "mild_success": "Decent. They use the first half.",
            "mild_failure": "It sounds very like a famous advert for drain cleaner.",
            "failure": "It gets stuck in your own head for a week.",
            "critical_failure": "It's so catchy that a man crashes his mobility scooter. People blame you.",
            "checks": {
                "intelligence": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": ["mood_smug"],
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Sing it yourself",
            "description": "Into the big microphone.",
            "critical_success": "Your voice stops the town. Old men take off their hats.",
            "success": "A lovely take, first time.",
            "mild_success": "They add a great deal of echo and it's fine.",
            "mild_failure": "You sing 'Puddle' too low every single time.",
            "failure": "Your voice cracks and they keep that version.",
            "critical_failure": "The microphone seems to dislike you and squeals until it breaks.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": -20,
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Pretend you only hum other people's tunes",
            "description": "Slip away.",
            "critical_success": "They admire your honesty and give you a box of old records to enjoy.",
            "success": "They accept it and you're free.",
            "mild_success": "They make you hum one for reference.",
            "mild_failure": "They record you protesting and use that.",
            "failure": "Your protest becomes the jingle. You hear yourself saying 'no' all day.",
            "critical_failure": "The town thinks you stole a tune and nobody can say which.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
        },
    ],
}
