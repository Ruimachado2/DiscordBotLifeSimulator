# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_driveway_chalk_line [neighbours/after_neighbour_driveway_chalk_line.py]: draw_your_own_line_slightly_wider on a loss (in 2 to 8 days)
#   after_neighbour_driveway_chalk_line_well [neighbours/after_neighbour_driveway_chalk_line_well.py]: draw_your_own_line_slightly_wider on a win (in 2 to 8 days)
# --- End of story links ---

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
        "Your wheelie bin is a hand's width over it."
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
            "critical_failure": "It rains. The chalk runs across the drive and into your shoes, your socks and the dog next door.",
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
            "label": "Tuck the bin in and say nothing",
            "key": "fold_the_wing_mirror_in_and_say_nothing",
            "description": "Tuck it in. Win the moral high ground.",
            "critical_success": "The neighbour sees the tucked-in bin, blushes, and leaves a box of eggs on your step.",
            "success": "The bin moves over and the matter closes. You feel quietly noble.",
            "mild_success": "The bin moves over, and you feel nobler than anyone has ever been about a bin.",
            "mild_failure": "You tuck the bin in, but the drive slopes and it rolls back out. The line wins.",
            "failure": "You tuck it in and out so many times that a wheel comes off in your hand.",
            "critical_failure": "The tucked-in bin is flattened by their delivery van. They say it was in the way.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Knock and talk it over",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_sugar_ledger",
                                "option": "invite_her_in_for_tea",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You mention the sugar, and how well that ended over tea. The kettle goes on and the line is rubbed out together.",
                    "failure": "They've heard you're a soft touch from number nine, and arrive with a ledger of parking.",
                }
            ],
            "description": "Just a chat. About a line.",
            "critical_success": "You have a lovely chat, share tea and agree a new rota. Your driveway is shared with a friend.",
            "success": "You agree what goes where. The chalk line is rubbed out together.",
            "mild_success": "You agree on a compromise that satisfies neither of you, which is the point of a compromise.",
            "mild_failure": "They agree, with a tight smile, to everything except the line.",
            "failure": "The conversation goes in circles, ending with 'well, I measured'.",
            "critical_failure": "They produce a laminated plan of the driveway. It has a key. You are not on it.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Let the street decide",
            "description": "You've friends on the Close. Use them.",
            "conditions": {"rep": {"neighbours": {"min": 3}}},
            "critical_success": "The whole Close turns out, paces it and rules in your favour. Someone paints your name on your side.",
            "success": "A show of hands settles it. You get your hand's width back.",
            "mild_success": "The street rules for the middle, and brings biscuits.",
            "mild_failure": "Half the street remembers their own grievances and it becomes a long evening.",
            "failure": "The vote goes to the neighbour, who has been baking.",
            "critical_failure": "By nightfall every drive on the Close has a chalk line, and they blame you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
