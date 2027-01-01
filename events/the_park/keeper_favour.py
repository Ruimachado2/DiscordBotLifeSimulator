# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_keeper_hat [the_park/keeper_hat.py]: any option on a win (in 4 days)
# --- End of story links ---

# The Keeper Remembers

EVENT = {
    "id": "park_keeper_favour",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Keeper Remembers",
    "after": {"event": "park_keeper_hat", "outcome": "win", "in_days": 4},
    "description": "The park keeper has not forgotten the business with the hat. He beckons you to his shed and says he'd like to do you a favour, 'within the powers of the office'.",
    "options": [
        {
            "label": "Ask for a key to the park",
            "description": "Midnight strolls await.",
            "critical_success": "He hands you a huge iron key and the right to sit on any bench, occupied or not.",
            "success": "You're given a spare key and a look that says don't be daft with it.",
            "mild_success": "He lends you a key that only opens the small gate.",
            "mild_failure": "He gives you the key to the shed by mistake and then asks for both back.",
            "failure": "He says that isn't within the powers of the office and seems hurt you asked.",
            "critical_failure": "He gives you the key, you lock him in his shed, and it takes all afternoon to explain.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Ask for cuttings",
            "description": "Something green to take home.",
            "critical_success": "He gives you a cutting from the rose he's been breeding for thirty years. People stop you in the street to admire it.",
            "success": "You leave with an armful of cuttings and clear instructions.",
            "mild_success": "You get one cutting and a long talk about aphids.",
            "mild_failure": "What he gave you turns out to be a stick.",
            "failure": "You get a rash from something he insists is friendly.",
            "critical_failure": "The cutting grows overnight through your window and you have to replace the glass.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "money_lost": {"critical_failure": -100},
        },
        {
            "label": "Ask him to sort out the geese",
            "description": "Since he's offering.",
            "critical_success": "He has one quiet word behind the shed. The geese nod to you politely for the rest of your visit.",
            "success": "The geese agree to a truce on weekdays.",
            "mild_success": "The geese agree to one path, and you can't use it.",
            "mild_failure": "He says the geese sorted him out years ago.",
            "failure": "The geese hear you asked.",
            "critical_failure": "The geese hold a tribunal and you're found guilty of being a tell-tale.",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": 20},
            "standing": {
                "critical_failure": {"geese": "-2"},
                "failure": {"geese": "-1"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+1"},
            },
            "critical_failure_effects": {"stress": 30},
        },
    ],
}
