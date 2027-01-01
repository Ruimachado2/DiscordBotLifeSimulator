# Crazy Golf Fury

EVENT = {
    "id": "date_crazy_golf_fury",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "Crazy Golf Fury",
    "description": (
        "A relaxed date at the seaside crazy golf course. Your date swings "
        "gently through the first two holes and chuckles at the windmill. "
        "Then you take the lead on hole three.\n\n"
        "Something changes behind their eyes. They put down their ice cream "
        "and start stretching their wrists."
    ),
    "options": [
        {
            "label": "Let them win",
            "description": "It's only a game. Mostly.",
            "critical_success": "You miss the clown's mouth so beautifully that your date weeps with joy. They kiss you on the cheek by the lighthouse hole.",
            "success": "You tank the last few holes with grace. Your date gloats lightly and treats you to chips.",
            "mild_success": "They win, you smile, and you spend the rest of the day hearing about their 'natural gift'.",
            "mild_failure": "You throw it so obviously that your date notices. They are insulted and play the last six holes in silence.",
            "failure": "You play badly and yet they still seem furious. 'You didn't even try,' they say, which is sort of true.",
            "critical_failure": "In trying to lose, you accidentally hole in one on the last. Your date's face goes very still.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "-XS"},
        },
        {
            "label": "Play to win",
            "description": "Fair is fair. Putt like you mean it.",
            "critical_success": "You win by seven strokes, and your date respects it. They shake your hand, then buy you a lolly and ask for a rematch next week.",
            "success": "You win by a hair. Your date is gracious, if a bit pink in the face, and says you are 'surprisingly ruthless'.",
            "mild_success": "You narrowly win, and spend the next ten minutes consoling your date. It still feels like a victory.",
            "mild_failure": "You are ahead until the windmill, which swallows your ball for ever. Your date takes the lead.",
            "failure": "Your date wins with a series of trick shots that appear to be rehearsed. You suspect they practise at night.",
            "critical_failure_effects": {"happiness": -25},
            "critical_failure": "Your date goes into a fury over the clown hole, hurls a putter into the pond and has to be talked out by a teenager in a visor.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "-XS", "stress": "+S"},
        },
        {
            "label": "Make up silly new rules",
            "description": "Double points for style.",
            "critical_success": "Your rules take over the course. Strangers join in, a child is appointed referee, and your date laughs until their sides hurt.",
            "success": "Your date loves the new rules, and the afternoon becomes a silly joy. You both lose the scorecard happily.",
            "mild_success": "The rules are a bit confusing, but your date plays along, shouting 'Ruling!' at intervals.",
            "mild_failure": "Your rules favour you and your date notices on hole twelve. They propose a new rule on spite.",
            "failure": "Nobody understands the rules, including you. The course attendant asks you to leave.",
            "critical_failure": "Your 'double points for trees' rule leads to a ball up an actual tree. The fire brigade is mildly called.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Suggest ice cream instead",
            "description": "Lower the temperature, and the stakes.",
            "critical_success": "Your date puts the putter down, sighs and says you're a genius. You walk along the pier with ice cream, and the afternoon goes beautifully.",
            "success": "The ice cream works its magic, and your date's smile returns. You finish the afternoon on a bench.",
            "mild_success": "Your date agrees, but takes the scorecard with them to settle it 'after'.",
            "mild_failure": "The ice cream van is closed, and your date takes this as a sign to carry on with the course.",
            "failure": "A seagull steals both ice creams. Your date blames you, and accuses you of baiting it.",
            "critical_failure": "The seagull and your date get into a fight. The seagull wins, and so does the chip shop owner who takes a photo.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+S", "stress": "-S"},
        },
    ],
}
