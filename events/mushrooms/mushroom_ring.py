# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   shroom_arrival [mushrooms/arrival.py]: eat_the_purple_one, give_each_head_its_own_mushroom (next day)
# --- End of story links ---

# Four mushrooms, four effects. The purple one starts the toadstool dream,
# whatever the dice say (arrival.py, the next day).

DREAM = {"place": "toadstool_dream"}
ARRIVAL = {"event": "shroom_arrival", "in_days": 1}

EVENT = {
    "id": "shroom_ring",
    "title": "The Ring of Four Mushrooms",
    "once": True,
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "description": (
        "In a damp corner of the woods you find four mushrooms growing in a perfect ring: "
        "a red one with white spots, a blue one, a yellow one and a purple one. A small "
        "handwritten sign says 'ONE EACH. NO SWAPS.'\n\n"
        "You're suddenly, unreasonably peckish."
    ),
    "options": [
        {
            "label": "Eat the red one",
            "description": "White spots. Very traditional.",
            "critical_success": "You become twice as strong. You carry a fallen tree home for no reason, and it feels as light as a twig.",
            "success": "A warm, fizzing strength runs down your arms. You jog home and don't even notice the hill.",
            "mild_success": "You feel a bit stronger and a lot hiccuppy.",
            "mild_failure": "Your stomach is very unhappy. You walk home very carefully.",
            "failure": "You spend the night on the bathroom floor, learning every tile by name.",
            "critical_failure": "The spots, it turns out, were a warning.",
            "deadly": "Ate the red mushroom with the white spots",
            "checks": {"health": 1},
            "effects": {"fitness": "+L", "health": "+M"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Eat the blue one",
            "description": "It looks clever, somehow.",
            "critical_success": "For one glorious hour you understand everything, including tax. You write most of it down.",
            "success": "Your thoughts line up neatly for once. The ideas keep coming all week.",
            "mild_success": "You have one very good idea and forget half of it.",
            "mild_failure": "You count the leaves on a bush to be sure nobody has moved them.",
            "failure": "You become certain that the squirrels are taking notes. It takes days to shake off.",
            "critical_failure": "You're convinced a bench is following you. You go home the long way, several times.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["mood_inspired"]},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Eat the yellow one",
            "description": "It smells faintly of custard and good news.",
            "critical_success": "You glow like a bedside lamp. Strangers stop to tell you their good news, and you're thrilled for every one.",
            "success": "A golden warmth settles in your chest. You're delighted by gates, puddles and people.",
            "mild_success": "You feel pleasantly golden, mostly from the knees down.",
            "mild_failure": "It tastes of old cheese, and so, for a while, do you.",
            "failure": "You smell so strongly that a cat follows you home and brings friends.",
            "critical_failure": "The smell can't be described, though several neighbours try, in writing.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"social": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["mood_golden"]},
            "failure_sets": {"flags": ["mood_smells_of_fish"]},
        },
        {
            "label": "Eat the purple one",
            "description": "It's humming. Just quietly, to itself.",
            "critical_success": "The world unfolds like a pop-up book. You float gently down into it, feeling wonderful.",
            "success": "The trees turn lilac and start waving. You wave back, and then you're somewhere else.",
            "mild_success": "The colours get loud. You sit down for a second, somewhere else.",
            "mild_failure": "The ground turns to jelly and you sink through it, grumbling.",
            "failure": "The sky tips sideways and pours you out somewhere you've never been.",
            "critical_failure": "You fall upwards through several skies, shouting, and land on your dignity.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": DREAM,
            "failure_sets": DREAM,
            "followup": ARRIVAL,
            "failure_followup": ARRIVAL,
        },
        {
            "label": "Give each head its own mushroom",
            "description": "Purple for you, yellow for Gary. No swaps.",
            "critical_failure": "You both reach for the purple one and fight over it on the way down.",
            "failure": "Gary eats yours. You get the aftertaste and the trip.",
            "mild_failure": "Gary complains about his for the whole journey downwards.",
            "mild_success": "You float off while Gary tells you he feels golden.",
            "success": "You drift away happy, and Gary hums all the way there.",
            "critical_success": "Two heads, one glorious afternoon. You've never agreed with each other so completely.",
            "conditions": {
                "flags": ["mut_second_head"],
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "place": "toadstool_dream",
                "flags": ["mood_golden"],
            },
            "failure_sets": {
                "place": "toadstool_dream",
            },
            "followup": {
                "event": "shroom_arrival",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "shroom_arrival",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
