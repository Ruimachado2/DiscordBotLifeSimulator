# The friendly clown's finale: it asks to be the best friend.

EVENT = {
    "id": "cast_clown_best_friend",
    "title": "A Clown for Life",
    "description": (
        "{clown} has climbed down from the mantelpiece for the first time in daylight. "
        "It's standing on the kitchen table holding a friendship bracelet, made of "
        "tiny hats.\n\n"
        "'Two hundred years,' it says, 'and nobody ever made me tea. Will you be my best friend?'"
    ),
    "conditions": {"cast": {"clown": {"min": 4}}, "flags": ["-best_friend"]},
    "weight": 3,
    "options": [
        {
            "label": "Become best friends",
            "description": "Weirder friendships have happened. Not many.",
            "critical_success": "You put on the bracelet and {clown} does a tiny cartwheel. From now on, it's your best friend: it comes to the pub, it remembers your birthday, and it terrifies anyone who's mean to you.",
            "success": "You put on the bracelet. {clown} hugs your thumb. You have a best friend, and it's made of porcelain, and that's fine.",
            "mild_success": "You say yes, a bit awkwardly. {clown} doesn't mind. It's your best friend now, awkward or not.",
            "mild_failure": "You try the bracelet on, but it's far too small. {clown} says it will make a bigger one, and looks a little hurt.",
            "failure": "You hesitate a moment too long. {clown} climbs back onto the mantelpiece without a word.",
            "critical_failure": "You laugh, because you think it's a joke. It isn't. {clown} snaps the bracelet in two.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["best_friend"], "cast": {"clown": "friend"}},
            "failure_sets": {"cast": {"clown": "-2"}},
        },
        {
            "label": "Stay good friends",
            "description": "Best friends is a big step for a cursed object.",
            "critical_success": "{clown} understands. You agree on Sunday teas and a new hat every birthday. It's a lovely arrangement.",
            "success": "You stay good friends. {clown} keeps the bracelet for later, just in case.",
            "mild_success": "{clown} says 'fair enough' and goes back to guarding the house. Things carry on much as before.",
            "mild_failure": "{clown} nods, but the cream teas stop for a week.",
            "failure": "{clown} hears 'no' and nothing else. It sulks on the mantelpiece in a black hat.",
            "critical_failure": "{clown} takes it very badly. Your house is full of hats by morning, every single one of them black.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"clown": "-2"}},
        },
        {
            "label": "Ask what happened to its last owner",
            "description": "Two hundred years is a long time. Where did they all go?",
            "critical_success": "{clown} tells you, and it's all rather sweet: they all lived long, happy lives and died in bed of old age. It misses every one of them. You both have a little cry.",
            "success": "'They moved on,' it says, 'and they sent postcards.' It shows you the postcards. They're real. You feel better.",
            "mild_success": "{clown} changes the subject, but not in a sinister way. Probably.",
            "mild_failure": "{clown} says it 'doesn't like to talk about Gerald'. You decide not to ask about Gerald.",
            "failure": "{clown} just stares. 'Why would you ask that?' it says. 'Why would you ask that today?'",
            "critical_failure": "{clown} opens a tiny cupboard in its chest you didn't know it had. Inside are six wedding rings. It closes it again, and smiles.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"clown": "+1"}},
            "failure_sets": {"cast": {"clown": "-3"}},
        },
    ],
}
