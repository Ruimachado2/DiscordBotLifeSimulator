# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_famous_dog [celebrity_encounters/famous_dog.py]: give_him_back_politely on a win (in 6 to 15 days)
# --- End of story links ---

# Follows giving Sir Waffles back: he doesn't forget people who were polite.

EVENT = {
    "id": "celeb_sir_waffles_sends",
    "title": "Sir Waffles Sends a Car",
    "description": "A very small, very long posh car pulls up. The driver hands you a card with a paw print on it. Sir Waffles, the sausage dog you gave back so politely in the park, is retiring from public life, and you're the only person he wishes to see.",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "after": {
        "event": "celeb_famous_dog",
        "option": "give_him_back_politely",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "options": [
        {
            "label": "Sit with him on the velvet cushion",
            "description": "Just the two of you.",
            "critical_success": "He rests his chin on your knee for an hour and then pushes a cheque from his dog food advert towards you. His four assistants cry.",
            "success": "A quiet, lovely afternoon. You leave calmer than you've been in months, with a signed biscuit.",
            "mild_success": "He sleeps the whole time. It's still very nice.",
            "mild_failure": "You sit on his favourite toy. It squeaks for what feels like a full minute.",
            "failure": "He has changed his mind about you and turns his back. You sit facing his bottom until the car returns.",
            "critical_failure": "You offer him the wrong biscuit. You're escorted out past the press.",
            "effects": {"happiness": "+L", "stress": "-M", "money": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Offer to run his online page",
            "key": "offer_to_take_over_the_account",
            "description": "Somebody has nine million followers to look after.",
            "critical_success": "He places a paw on the phone: the job is yours. The first advert you post pays very well.",
            "success": "You do a tasteful farewell post and are paid for your trouble.",
            "mild_success": "You manage one post about a stick. It does modestly.",
            "mild_failure": "You post a cat by mistake. It causes big trouble.",
            "failure": "Nine million people notice immediately that it isn't him.",
            "critical_failure": "You sign something without reading it and now you are responsible for his clothes brand.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Take him for one last ordinary walk",
            "description": "No cameras. Just sticks.",
            "critical_success": "He rolls in something dreadful and has never looked happier. He barks at you to come again, any time.",
            "success": "A proper walk with proper sniffing. You both come home muddy and content.",
            "mild_success": "It rains, and you carry him most of the way.",
            "mild_failure": "He sits down at the first corner and will not move until a car is sent.",
            "failure": "A photographer jumps out of a bush and by teatime the news says you're a dog thief in the park.",
            "critical_failure": "He gets off his lead and you spend until dark shouting 'SIR WAFFLES' across the park, while people laugh.",
            "effects": {"health": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Send the car back with a note",
            "description": "You had your moment.",
            "critical_success": "He has the note read to him twice and frames it. A signed paw print arrives, larger than the last one.",
            "success": "The driver nods, impressed that you can say no.",
            "mild_success": "The driver shrugs. You watch the tiny limousine go, a bit sadly.",
            "mild_failure": "The limousine can't turn round in your road and blocks it for an hour. The neighbours know who to blame.",
            "failure": "His fans find out you refused to see him.",
            "critical_failure": "He records a video of himself looking out of a rainy window, with your name on it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
        },
    ],
}
