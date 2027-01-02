# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_lozenge_man [waiting_rooms/lozenge_man.py]: offer_him_a_lozenge on a win (in 4 to 12 days)
# --- End of story links ---

# The Seat by the Cougher

EVENT = {
    "id": "wait_coughing_man",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Man with the Cough",
    "description": "There's one empty chair at the doctor's, next to a man whose cough is so long that it has a second verse, like a song.",
    "options": [
        {
            "label": "Sit down anyway",
            "description": "Your legs are tired.",
            "critical_success": "He turns out to be charming and the cough is just a tickle. He gives you a tip on a horse.",
            "success": "You hold your breath politely and get away with it.",
            "mild_success": "You only get a mild sniffle.",
            "mild_failure": "He shows you the handkerchief.",
            "failure": "You catch the whole cough, from start to finish.",
            "critical_failure": "You catch it, and a second thing he'd been saving.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "ail_bug_going_round",
                                "option": "soldier_on_as_normal",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "You've already had the worst colds this town has, and nothing gets through.",
                    "failure": "You carried on through one illness already. This one has a second verse.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_lozenge_man",
                                "option": "ask_about_the_cough",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It's the man whose cough you know all about. You hold your breath at the right verse and get away with it.",
                    "failure": "You knew every verse of that cough. Now you can perform it yourself.",
                },
            ],
        },
        {
            "label": "Stand by the door",
            "description": "Fresh air and dignity.",
            "critical_success": "You hold the door for everyone and are called first as a reward for good manners.",
            "success": "You stay well and your calves get a workout.",
            "mild_success": "You're fine, but the draught is fierce.",
            "mild_failure": "The door hits you every time anyone comes in.",
            "failure": "They assume you've left and cross you off.",
            "critical_failure": "You're standing on the mat that opens the doors, which open and close for half an hour.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Offer him a lozenge",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_lozenge_man",
                                "option": "take_one_from_the_tin",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It's your friend with the dented tin. He takes yours to be polite, goes quiet, and the room is grateful.",
                    "failure": "It's your friend with the dented tin, and he is hurt that yours isn't from a tin at all.",
                },
            ],
            "description": "Fight it at the source.",
            "critical_success": "The cough stops for the first time since spring. Everyone stands up to cheer.",
            "success": "He takes it, goes quiet and everyone gives you grateful looks.",
            "mild_success": "It works for two minutes.",
            "mild_failure": "He chokes on it, briefly, and blames you.",
            "failure": "It was a mint from the bottom of your pocket, with a button on it.",
            "critical_failure": "He sucks it, coughs it out at speed and breaks the little clock.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
