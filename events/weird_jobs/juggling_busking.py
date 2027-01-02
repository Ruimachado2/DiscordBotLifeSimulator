# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_weird_juggling_busking [weird_jobs/after_weird_juggling_busking.py]: do_the_classic_three_eggs on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A pitch for a unicycle juggler. Only drawn once the character has learned
# to juggle (the mentor's lesson, events/cast/mentor_training.py).

EVENT = {
    "id": "weird_juggling_busking",
    "title": "The Empty Pitch",
    "description": (
        "The street performer's spot outside the post office is free. The human statue has gone on holiday, and so many people complained about the man with the accordion that he was told to leave.\n\nYou still have the unicycle. You can still do your juggling act."
    ),
    "conditions": {"experiences": ["juggling"]},
    "weight": 2,
    "options": [
        {
            "label": "Do the classic three eggs",
            "description": "And a cabbage, for people who really know juggling.",
            "critical_success": "A coach party stops. Then another. Your hat fills with notes and a voucher for the garden centre.",
            "success": "A solid show. People clap, coins rain into the hat and nobody gets yolk on them.",
            "mild_success": "A small crowd, a few coins and one very interested dog.",
            "mild_failure": "The crowd is mostly pigeons. They don't carry change.",
            "failure": "It's windy. The eggs go one way, the cabbage another and the audience a third.",
            "critical_failure": "You drop all three eggs on a traffic warden. You get 2p in your hat and a telling-off.",
            "checks": {"fitness": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Juggle whatever the crowd hands you",
            "description": "Brave. Possibly foolish.",
            "critical_success": "A teapot, a wellington and a live lobster, all airborne. The local paper calls you a marvel and the lobster looks proud.",
            "success": "A shoe, a loaf and an umbrella. It shouldn't work. It does, and the hat does very well.",
            "mild_success": "You manage most things. The pensioner gets her handbag back eventually, and tips anyway.",
            "mild_failure": "Somebody hands you a paving slab. You say no, and the crowd stops having fun.",
            "failure": "You drop a stranger's phone. All the money in your hat goes on fixing the screen.",
            "critical_failure": "Somebody hands you a goose. The goose does not wish to be juggled, and says so for some time, with its beak.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "social": "+M"},
            "failure_effects": {"money": "-S"},
            "standing": {"critical_failure": {"geese": "-1"}},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Teach the local children",
            "description": "Pass on the ancient ways.",
            "critical_success": "By teatime the whole street can juggle. A banner goes up with your name on it, spelt nearly right.",
            "success": "They're hopeless and they love it. Their parents bring you cake.",
            "mild_success": "One of them gets the hang of it. The rest just throw things.",
            "mild_failure": "They ask why you haven't got a proper job. You have no good answer.",
            "failure": "Somebody's cabbage goes through somebody's window. You have to pay for it.",
            "critical_failure": "They form a unicycle gang and ride off with yours. You get it back on Thursday, sticky.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Leave the unicycle at home",
            "description": "Some gifts are private.",
            "critical_success": "You spend the afternoon on a bench with a pasty, feeling like a retired legend. It's perfect.",
            "success": "A quiet day. The unicycle doesn't seem to mind.",
            "mild_success": "You go home, then juggle two satsumas in the kitchen, just for yourself.",
            "mild_failure": "A mime takes the pitch and does very well. You watch, pretending not to care.",
            "failure": "You see your mentor at the pitch, looking round for you, holding eggs.",
            "critical_failure": "Your mentor finds you on the bench, says nothing at all and hands you a cabbage. It's heavy with disappointment.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
