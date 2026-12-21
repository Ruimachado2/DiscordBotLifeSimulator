# The Driveway Chalk Line

EVENT = {
    "id": "neighbour_driveway_chalk_line",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Driveway Chalk Line",
    "description": (
        "You and the neighbours share a driveway. This morning a "
        "perfectly straight white chalk line has appeared down the "
        "middle, drawn with a ruler and the quiet confidence of someone "
        "who has been thinking about it for years.\n\n"
        "Your wing mirror is a hand's width over it."
    ),
    "options": [
        {
            "label": "Rub it out with a wet cloth",
            "description": "Chalk is not law.",
            "critical_success": "The line is gone, with nothing but a sparkle on the concrete. By afternoon the neighbours act as if nothing has happened.",
            "success": "The line fades. A new, much shakier one appears by evening, and you let it go.",
            "mild_success": "You rub out most of it. The rest stays as a faint ghost line.",
            "mild_failure": "The chalk smears into a wide white smudge, and now you both have a border and a cloud.",
            "failure": "You rub for twenty minutes, and the neighbour comes out to watch, silently, arms folded.",
            "critical_failure": "It rains. The chalk runs across the drive and into your shoes, your car and the dog next door.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Draw your own line, slightly wider",
            "description": "Negotiation, by chalk.",
            "critical_success": "They look at your line, look at theirs, and shake your hand. A treaty is signed in coloured chalk.",
            "success": "You draw a new line half a foot over. They leave it. A tense peace holds.",
            "mild_success": "The line sticks for a week, after which a new line appears slightly back.",
            "mild_failure": "They add a second line and you realise it is going to be a long summer.",
            "failure": "They draw yet another line and write 'MINE' in tiny letters on their side.",
            "critical_failure": "Within a week the driveway looks like a hopscotch board from a very angry school.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Fold the wing mirror in and say nothing",
            "description": "Fold it. Win the moral high ground.",
            "critical_success": "The neighbour sees the folded mirror, blushes, and leaves a box of eggs on your step.",
            "success": "The mirror folds and the matter closes. You feel quietly noble.",
            "mild_success": "The mirror folds, and you feel nobler than anyone has ever been about a mirror.",
            "mild_failure": "You fold the mirror but forget and it snaps back out. The line wins.",
            "failure": "You fold it so many times it stops folding and falls off in your hand.",
            "critical_failure": "The folded mirror is clipped by their delivery van. They say it was in the way.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Knock and talk it over",
            "description": "Just a chat. About a line.",
            "critical_success": "You have a lovely chat, share tea and agree a new rota. Your driveway is shared with a friend.",
            "success": "You agree who parks where. The chalk line is rubbed out together.",
            "mild_success": "You agree on a compromise that satisfies neither of you, which is the point of a compromise.",
            "mild_failure": "They agree, with a tight smile, to everything except the line.",
            "failure": "The conversation goes in circles, ending with 'well, I measured'.",
            "critical_failure": "They produce a laminated plan of the driveway. It has a key. You are not on it.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
