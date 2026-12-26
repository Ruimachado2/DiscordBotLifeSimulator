"""
Mutations, as in Caves of Qud: odd changes to the body that stack up
(unlike forms, which replace each other). A mutation is a flag whose
name starts with "mut_", given by cards ("sets": {"flags":
["mut_gills"]}, or "mut_random" for one the character doesn't have
yet). Each works like a trait (data/traits.py), good side and bad side
together, and comes with its own option: on some polls it is added to
whatever the event is ("🧬 Use your third arm"), so mutants get choices
nobody else has. engine/mutations.py decides when.

    "mut_name": {
        "name": "Shown to players",
        "emoji": "🦾",
        "description": "What it does, in a few words",
        "checks": {"health": 1, "social": -1},  # like traits: the good and the bad
        "daily": {"stress": 1},                  # (optional) every day
        "categories": {...},                     # (optional) likelier events
        "option": {...},   # the option it adds to polls: an ordinary card
                           # option (all six outcome texts, effects...),
                           # written to fit any event. No {names}.
    }
"""

from ..types import Mutation

MUTATIONS: dict[str, Mutation] = {
    "mut_third_arm": {
        "name": "Third arm",
        "emoji": "🦾",
        "description": "Very handy. People stare",
        "checks": {"health": 1, "social": -1},
        "option": {
            "label": "🧬 Use your third arm",
            "description": "Two arms are for amateurs.",
            "critical_success": "Your third arm handles everything while your other two wave casually at onlookers. It's like watching a magic trick. Someone asks for your autograph, and you sign it with all three hands.",
            "success": "Your third arm reaches round, sorts it out and gives a little thumbs up. Problem solved, with a hand to spare.",
            "mild_success": "Your third arm helps, but it also scratches your nose at the worst moment. Still, it gets there.",
            "mild_failure": "Your third arm has other ideas and spends the whole time waving at a dog.",
            "failure": "All three arms try to help at once. They get tangled. You fall over in a knot of elbows.",
            "critical_failure": "Your third arm slaps someone important. You can't explain it. You can't even apologise properly: it's still slapping.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
    },
    "mut_gills": {
        "name": "Gills",
        "emoji": "🐟",
        "description": "Breathes underwater, needs a damp towel",
        "checks": {"health": 1},
        "daily": {"stress": 1},
        "categories": {"travel_mishaps": 0.5},
        "option": {
            "label": "🧬 Escape into the nearest water",
            "description": "A pond, a river, a big puddle. Your gills will do the rest.",
            "critical_success": "You dive into the nearest water and simply vanish. Three hours later you surface somewhere lovely, refreshed and with a new friend (a pike).",
            "success": "You slip into the water and breathe easy while everything sorts itself out up above. You come out calm and damp.",
            "mild_success": "You hide in a garden pond. It's a small pond, but the goldfish are good company.",
            "mild_failure": "The only water nearby is a paddling pool. You lie in it, gills flapping, while children watch.",
            "failure": "The 'water' turns out to be a fountain full of coins and a security guard. You are escorted out, dripping.",
            "critical_failure": "You dive into what looks like a lake. It's a car park after the rain, and it's two centimetres deep.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": "-M", "social": "-S"},
        },
    },
    "mut_photosynthesis": {
        "name": "Photosynthesis",
        "emoji": "🌿",
        "description": "Slightly green; lunch is sunshine",
        "checks": {"social": -1},
        "daily": {"money": 1, "happiness": 1},
        "option": {
            "label": "🧬 Stand in the sun and think about it",
            "description": "Recharge first. Decide later.",
            "critical_success": "You stand in a sunbeam until you glow. The answer arrives, along with a feeling of deep peace and a small flower behind your ear.",
            "success": "Twenty minutes in the sun and you feel brilliant, green and wise. Whatever the problem was, it seems smaller now.",
            "mild_success": "It's a bit cloudy, but you get enough sun to feel better. You still don't know what to do.",
            "mild_failure": "A cloud parks itself over you all afternoon. You wilt slightly and nothing gets solved.",
            "failure": "A gardener mistakes you for a hedge and trims you. Your fringe will never recover.",
            "critical_failure": "You fall asleep in the sun and wake up with roots. It takes the fire brigade an hour to dig you out.",
            "checks": {"happiness": 1},
            "effects": {"health": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
    },
    "mut_precognition": {
        "name": "Precognition",
        "emoji": "🔮",
        "description": "Sees the future, wrong half the time",
        "checks": {"intelligence": 1},
        "daily": {"stress": 1},
        "option": {
            "label": "🧬 Trust your vision of the future",
            "description": "You've seen how this ends. Probably.",
            "critical_success": "Your vision was spot on. You do exactly the right thing at exactly the right moment, and everyone thinks you're a genius.",
            "success": "You saw it coming and you dodge the worst of it. People look at you strangely, but it worked.",
            "mild_success": "Your vision was half right. Unfortunately, it was the boring half.",
            "mild_failure": "Your vision was about a completely different day. You confidently prepare for a llama that never comes.",
            "failure": "You act on your vision, which turns out to have been a dream about cheese. It does not help.",
            "critical_failure": "Your vision was the exact opposite of what happens. You walk straight into the disaster you were trying to avoid.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    },
    "mut_telepathy": {
        "name": "Telepathy",
        "emoji": "🧠",
        "description": "Hears thoughts. Everyone's. All the time",
        "checks": {"social": 2},
        "daily": {"stress": 2},
        "option": {
            "label": "🧬 Read everyone's mind",
            "description": "Find out what they're really thinking.",
            "critical_success": "You read every mind in the room and know exactly what to say. It's like having the answers to an exam. You come out of it adored.",
            "success": "You hear what they're thinking and play it perfectly. Nobody knows how you knew.",
            "mild_success": "You read their minds. Mostly they're thinking about lunch. It helps a little.",
            "mild_failure": "You read a mind you really wish you hadn't. You can't look them in the eye for a week.",
            "failure": "Everyone is thinking something rude about you at the same time. It's a lot.",
            "critical_failure": "Your telepathy goes the other way: everyone hears YOUR thoughts. Including that one.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+L", "social": "-S"},
        },
    },
    "mut_rubber_bones": {
        "name": "Rubber bones",
        "emoji": "🦴",
        "description": "Bounces instead of breaking",
        "checks": {"health": 2, "fitness": -1},
        "option": {
            "label": "🧬 Bounce your way through",
            "description": "Your bones are rubber. Gravity is a suggestion.",
            "critical_success": "You bounce off a wall, a lamp post and a bus, land on your feet and take a bow. People throw coins.",
            "success": "You boing through the whole thing like a cartoon. Nothing can hurt you, and it's tremendous fun.",
            "mild_success": "You bounce, mostly in the right direction. You end up a street away, but unharmed.",
            "mild_failure": "You bounce too high and get stuck on a roof. It takes a long time to come down.",
            "failure": "You bounce into a duck pond, then out, then back in. The ducks are livid.",
            "critical_failure": "You bounce off a trampoline and into the next town. Nobody there knows you, and the bus home takes four hours.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    },
    "mut_back_eye": {
        "name": "Eye in the back of your head",
        "emoji": "👁️",
        "description": "Nothing sneaks up on you. Hats are hard",
        "checks": {"intelligence": 1, "stress": 1, "social": -1},
        "categories": {"supernatural": 0.5},
        "option": {
            "label": "🧬 Look behind you",
            "description": "With the eye nobody else has.",
            "critical_success": "Your back eye spots the thing everyone else missed: the answer, a twenty-pound note and a pickpocket, all at once.",
            "success": "Your back eye sees what's coming and you step neatly out of the way. You feel extremely clever.",
            "mild_success": "You look behind you and see something useful, and also a man picking his nose. Mixed results.",
            "mild_failure": "Your back eye sees a ghost. It's probably nothing. It's probably not nothing.",
            "failure": "You lift your hair to use the back eye and everyone screams. The moment is gone.",
            "critical_failure": "Your back eye winks at a stranger. They take it the wrong way. It escalates.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"},
            "money_gained": {"critical_success": 20},
        },
    },
    "mut_glowing": {
        "name": "Radioactive glow",
        "emoji": "☢️",
        "description": "Never needs a torch. Shouldn't need a doctor",
        "checks": {"social": 1},
        "daily": {"health": -1},
        "categories": {"alien_abduction": 1, "mutant_spider": 0.5},
        "option": {
            "label": "🧬 Glow menacingly",
            "description": "Turn the brightness up. See what happens.",
            "critical_success": "You glow so bright that everyone stops, stares and does exactly what you say. You are briefly a minor god.",
            "success": "You light up like a lighthouse. People are impressed, a bit scared and very cooperative.",
            "mild_success": "You glow a gentle green. It's more 'night light' than 'menacing', but it gets their attention.",
            "mild_failure": "You glow, flicker and go out, like a bulb that needs changing. Someone laughs.",
            "failure": "You glow so bright you set off a Geiger counter. A van with a satellite dish follows you home.",
            "critical_failure": "You glow too bright and black out. You wake up in a lab with a scientist saying 'fascinating' a lot.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
    },
    "mut_quills": {
        "name": "Quills",
        "emoji": "🦔",
        "description": "Nobody messes with you. Nobody hugs you either",
        "checks": {"stress": 1, "social": -2},
        "option": {
            "label": "🧬 Puff up your quills",
            "description": "Back off. Way off.",
            "critical_success": "Your quills stand up in a magnificent spiky crown. Everyone backs off, respectfully. Your problems leave too.",
            "success": "One rattle of the quills and the situation sorts itself out. Nobody wants to argue with a hedgehog-person.",
            "mild_success": "Your quills work, but you also pop a passing child's balloon. You buy them a new one.",
            "mild_failure": "Your quills get stuck in a jumper, the furniture and a cushion. You leave wearing all three.",
            "failure": "You puff up your quills inside a car. The seats will never be the same.",
            "critical_failure": "You puff up at the worst moment and a quill fires into a policeman. It's a long afternoon.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"social": "-M", "money": "-S"},
            "money_lost": {"failure": "-XS", "mild_success": "-XS"},
        },
    },
    "mut_second_head": {
        "name": "A second head",
        "emoji": "🗣️",
        "description": "It's called Gary. Gary has opinions",
        "checks": {"intelligence": 2, "social": -1},
        "daily": {"stress": 1},
        "option": {
            "label": "🧬 Let Gary decide",
            "description": "Your second head has been dying to have a go.",
            "critical_success": "Gary is a genius. He solves everything in a sentence, charms the room and then has a little nap on your shoulder.",
            "success": "Gary takes over, makes some surprisingly good calls and only insults one person.",
            "mild_success": "Gary's plan sort of works. He takes all the credit, loudly.",
            "mild_failure": "Gary and you argue the whole time. Out loud. In public. Nothing gets done.",
            "failure": "Gary decides to sing instead. All of it. Every verse.",
            "critical_failure": "Gary makes a terrible decision, then denies it was him. Everybody saw it was him. He's right there.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    },
}

# The chance that a mutant's poll gets one of their mutation options
# (decided once per poll, so it doesn't change while people vote).
MUTATION_OPTION_CHANCE = 0.5

# Picking this flag on a card gives a random mutation the character
# doesn't have yet.
RANDOM_MUTATION = "mut_random"
