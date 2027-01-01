# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_fixer_the_walker [cast/fixer_the_walker.py]: rent_it_out on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# A favour for a friend: Big Sue mends a cupboard and it comes out bigger.

EVENT = {
    "id": "cast_fixer_extra_room",
    "title": "The Cupboard Is Bigger Now",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 2,
    "conditions": {"cast": {"fixer": {"min": 2}}, "living": "own_place"},
    "description": "{fixer} has mended your sticky cupboard door as a favour. 'No charge. You're one of the good ones.'\n\nBehind the door there is now a whole extra room, with a window, a smell of fresh paint and a view of somewhere with hills.",
    "options": [
        {
            "label": "Make it a room for yourself",
            "description": "An armchair. A lock. Silence.",
            "critical_success": "It is the most restful room in the world. An hour in there is worth a fortnight by the sea.",
            "success": "You put in a chair and a lamp and feel your shoulders come down for the first time in ages.",
            "mild_success": "It's lovely, though the door still sticks, so you're sometimes in there longer than planned.",
            "mild_failure": "The room is slightly smaller each time you look.",
            "failure": "The door sticks fast with you inside until {fixer} comes back.",
            "critical_failure": "The room wanders off in the night with your favourite chair in it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Rent it out",
            "description": "Room with hills. Very quiet.",
            "critical_success": "A very polite walker from the hills pays a year up front, in perfectly good money, and leaves you a cheese.",
            "success": "A quiet lodger takes it for a month and pays in advance.",
            "mild_success": "Someone rents it for a weekend.",
            "mild_failure": "The only applicant is a sheep from the other side of the window.",
            "failure": "Your tenant leaves through the window without paying, over the hills.",
            "critical_failure": "The sheep move in, all of them. You pay to have the place cleaned.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Climb out and explore the hills",
            "description": "Take a coat.",
            "critical_success": "You find a valley with the best air you've ever breathed and come home by teatime feeling ten years lighter.",
            "success": "A fine long walk. The window is exactly where you left it.",
            "mild_success": "You get as far as the first hill and a shower of rain.",
            "mild_failure": "The hills are further off than they look, and uphill both ways.",
            "failure": "You lose sight of the window and wander for hours.",
            "critical_failure": "You tumble down a slope that isn't on any map and limp home in the dark.",
            "checks": {"fitness": 1},
            "effects": {"health": "+M", "fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -20},
            "critical_failure_effects": {"health": -30, "stress": 25},
        },
        {
            "label": "Ask her to take it back",
            "description": "You only wanted the door to shut.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_fixer_singing_boiler",
                                "outcome": "win",
                                "option": "keep_the_singing",
                            },
                        ],
                    },
                    "success": "She bricks it up to a rousing chorus from the boiler, which is on her side. The door shuts beautifully.",
                    "failure": "She's offended. The boiler takes her part and sings something pointed all night.",
                },
            ],
            "critical_success": "{fixer} folds the room up like a deckchair and, feeling bad, fixes everything else you own that rattles.",
            "success": "She bricks it up in ten minutes. The door shuts beautifully.",
            "mild_success": "The room is gone, but the cupboard still smells of hills.",
            "mild_failure": "She takes the room and, by mistake, the shelves.",
            "failure": "She's offended. You don't give back a present.",
            "critical_failure": "She takes back the room, and a bit of your hallway with it. Then she sends a bill for the labour.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -160},
            "sets": {"cast": {"fixer": "-1"}},
            "failure_sets": {"cast": {"fixer": "-2"}},
        },
    ],
}
