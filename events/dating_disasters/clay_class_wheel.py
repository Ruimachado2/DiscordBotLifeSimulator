# The Spare Potter's Wheel

EVENT = {
    "id": "date_clay_class_wheel",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "The Spare Potter's Wheel",
    "description": "Evening pottery is full. You and the last arrival have to share one wheel, one apron and one enormous lump of clay.",
    "options": [
        {
            "label": "Make one pot together",
            "description": "Four hands.",
            "critical_success": "The pot comes out perfect, and you both want to keep it. You've been a couple ever since the day it was baked.",
            "success": "It's a lopsided jug and you both adore it. You're seeing each other on non-pottery nights too.",
            "mild_success": "It's more of an ashtray, but you go for chips to celebrate, and the chips become a regular thing.",
            "mild_failure": "The pot collapses and so does the conversation.",
            "failure": "They want a bowl and you want a vase. Neither gets either.",
            "critical_failure": "The clay flies off the wheel into their fringe. They switch to watercolours.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
                "stress": -1,
            },
        },
        {
            "label": "Show off on the wheel",
            "description": "You watched a video.",
            "critical_success": "You throw a vase so fine that the tutor applauds. Your partner at the wheel asks you to dinner and never really leaves.",
            "success": "A very respectable bowl appears. They're impressed, and you start seeing each other.",
            "mild_success": "Your mug has no handle and two rims, and they find you charming enough to start seeing you.",
            "mild_failure": "The wheel goes too fast and the clay goes everywhere except up.",
            "failure": "You make something that the whole class agrees not to mention.",
            "critical_failure": "Your pot reaches the ceiling light and stays there.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+XS",
            },
        },
        {
            "label": "Make your own thumb pot",
            "description": "Small and dignified.",
            "critical_success": "It survives the kiln and holds exactly one olive. You're thrilled.",
            "success": "A tidy little pot, all yours.",
            "mild_success": "It has your thumbprint in it, clearly.",
            "mild_failure": "It cracks a bit in the kiln.",
            "failure": "It comes back from the kiln as two pots, neither useful.",
            "critical_failure": "It explodes and takes the tutor's teapot with it.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Tidy the glaze shelf",
            "description": "Stay out of trouble.",
            "critical_success": "You discover a lost recipe for a blue nobody can name. The class is in awe.",
            "success": "You learn every glaze by heart.",
            "mild_success": "You learn most of them, and that 'oatmeal' is brown.",
            "mild_failure": "The labels were already wrong and now they're wronger.",
            "failure": "You drop a tub of green. It will be on your shoes for ever.",
            "critical_failure": "The whole shelf comes down. The class makes a new list of who looks after the shelf, with your name at the top.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
