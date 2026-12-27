# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_encore_scare [funfair/encore_scare.py]: jump_out_back on a win (in 2 days)
# --- End of story links ---

# Cobwebs and a Man Called Ray

EVENT = {
    "id": "fair_ghost_train",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Cobwebs and a Man Called Ray",
    "description": (
        "The ghost train has broken down halfway round. Ray, who runs it, says the skeleton "
        "has gone home with a headache and asks if anyone fancies helping out."
    ),
    "options": [
        {
            "key": "jump_out_back",
            "label": "Jump out in the dark",
            "description": "Stand in for the skeleton.",
            "critical_success": "You are terrifying. A rugby team comes out holding hands, and Ray says he has never seen such natural menace.",
            "success": "You get three good screams and one 'oh, you absolute swine'. Ray is delighted.",
            "mild_success": "You get one decent scream and a lot of polite waves. Ray says there's promise there.",
            "mild_failure": "You jump out at an empty car, repeatedly, with great commitment.",
            "failure": "A pensioner hits you with her handbag, then asks for Ray to complain about the quality of the skeleton.",
            "critical_failure": "You jump out, get caught on the track and are pushed round the whole ride on the front of a car, apologising.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+M", "money": "+XS"},
        },
        {
            "label": "Fix the train",
            "description": "How hard can one fuse be?",
            "critical_success": "You fix the train and improve the skeleton while you're at it. It now waves. Ray gives you a wad of notes and a rubber bat.",
            "success": "The train lurches back to life. Ray slips you a few coins for your trouble.",
            "mild_success": "The train goes again, backwards. Ray says people will take it as a feature.",
            "mild_failure": "Only the smoke machine comes back on. It doesn't go off again.",
            "failure": "The wrong wire. Your hair stands up for the rest of the day.",
            "critical_failure": "Every light on the fairground goes out. Ray points at you in the dark and somehow everyone sees.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Stay in your car",
            "description": "You bought a ride, not a shift.",
            "critical_success": "You sit in the dark and have the best nap of your year. Ray gives you your money back out of respect.",
            "success": "A peaceful wait among the plastic spiders. You feel strangely refreshed.",
            "mild_success": "It's restful, apart from the one spider that keeps tapping your ear.",
            "mild_failure": "Nobody comes for an hour. You know the skeleton's chair very well now.",
            "failure": "Something taps your shoulder. Ray says there's nobody else in there. You leave quickly.",
            "critical_failure": "Ray locks up for lunch with you still inside, and it is a long lunch.",
            "difficulty": "easy",
            "money_gained": {"critical_success": "+XS"},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
