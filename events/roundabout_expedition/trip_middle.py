# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_going_round [roundabout_expedition/trip_going_round.py]: any option except go_home_and_have_a_bath on a win (next day)
#   trip_mowers [roundabout_expedition/trip_mowers.py]: any option on a win (next day)
# Always books:
#   trip_talk [roundabout_expedition/trip_talk.py]: any option (in 2 to 5 days)
# --- End of story links ---

# Roundabout expedition, the end: arriving always sets
# reached_the_middle. Never say who keeps the lawn. Leads to trip_talk.

EVENT = {
    "id": "trip_middle",
    "title": "The Middle",
    "description": "The trees stop.\n\nThere's a lawn. It's perfectly round and perfectly striped. Every blade is the same height. In the exact centre there's a deckchair, a small table and a teapot in a knitted cosy.\n\nYou touch the pot. It's hot. There are two cups.",
    "followup_only": True,
    "faction": None,
    "after": [
        {
            "event": "trip_mowers",
            "outcome": "win",
        },
        {
            "event": "trip_going_round",
            "option": "go_back_in",
            "outcome": "win",
        },
        {
            "event": "trip_going_round",
            "option": "follow_whoever_s_still_with_you",
            "outcome": "win",
        },
    ],
    "sets": {
        "flags": [
            "reached_the_middle",
            "-trip_company",
            "-trip_with_sue",
            "-trip_with_pemberton",
            "-trip_with_bernadette",
            "-trip_with_gerald",
            "-trip_with_stranger",
            "-trip_sandwiches",
            "-trip_map",
            "-trip_rope",
            "-trip_high_spirits",
        ],
    },
    "options": [
        {
            "label": "Sit down and pour",
            "description": "Two cups. You can count.",
            "critical_success": "You shut your eyes for a moment. When you open them, the other cup's empty, and there's a second deckchair. It's folded, but it wasn't there before.",
            "success": "You sit in the sun and hear the traffic going round you, far away, like the sea. You've never been so exactly in the middle of anything.",
            "mild_success": "It's good tea, a bit strong. Nobody comes. The other cup steams.",
            "mild_failure": "You sit, and feel very strongly that it's somebody's seat. You drink standing up.",
            "failure": "You pour. It's the best tea you've ever had, and you put your elbow in the other one. You leave quickly.",
            "critical_failure": "The deckchair closes on you like a book. You reach the middle of the roundabout, and see most of it from inside some canvas.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+XL",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Share it with whoever came",
            "description": "Two cups, two of you. It's almost as if somebody knew.",
            "conditions": {
                "flags": [
                    "trip_company",
                ],
            },
            "critical_success": "You'll both be old one day, and one of you will only need to say 'the middle', and the other will put the kettle on.",
            "success": "You sit back to back on the perfect grass, and finish the pot, and laugh about the bus driver.",
            "mild_success": "You clink cups. There isn't much to say, so you say nothing, for nearly an hour.",
            "mild_failure": "You take turns with the deckchair, and time each other.",
            "failure": "You bicker about the deckchair. The birds stop to listen. You go home not quite speaking.",
            "critical_failure": "You both reach for the pot at once. The cosy will never be the same. You leave a coin and tiptoe off.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+XL",
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Take your shoes off and walk on the grass",
            "description": "It's very, very striped.",
            "critical_success": "You lie down in the exact centre. For a while you can feel the whole town going round you, gently, all its lights on.",
            "success": "You walk one whole stripe, there and back. Everything you were cross about has gone somewhere.",
            "mild_success": "It's cool and soft, and it tickles. You wipe your feet before you start, which seems right.",
            "mild_failure": "It's lovely, but you can't stop thinking about the stripes. You go round the edge.",
            "failure": "The grass stands up again behind each step, briskly, as if it had been waiting for you to finish.",
            "critical_failure": "You leave one clear footprint. You try to brush it out. It's now a very large footprint. You flee.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-XS",
            },
        },
        {
            "label": "Plant the town's flag",
            "description": "It's a tea towel on a stick, but it's the town's.",
            "critical_success": "There's a small brass socket in the grass, exactly the right size. The flag goes in with a click. The council will put up a plaque with your name on it.",
            "success": "You plant it by the path and take a photo. The council will have it framed.",
            "mild_success": "You plant it at the edge, where it isn't in the way. It'll do for the council.",
            "mild_failure": "You put it in crooked, and can't bear to touch the lawn again. It looks sorry for itself.",
            "failure": "You turn round to salute, and when you turn back the flag's been ironed, folded and put on the table.",
            "critical_failure": "The flag goes through something. There's a hiss. The lawn goes down very slightly at one side. The council will be writing to you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
            "standing": {
                "critical_success": {
                    "council": "+2",
                },
                "success": {
                    "council": "+1",
                },
                "critical_failure": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Wash up and leave a note",
            "description": "'Thank you for having us. Lovely lawn.'",
            "conduct": "kind",
            "critical_success": "A week later there's an envelope on your mat with no stamp. It says 'Any time.' There's a single blade of grass in it, cut perfectly straight.",
            "success": "You wash up in the birdbath and leave your note. As you go, you're sure you hear somebody say 'oh, that's nice'.",
            "mild_success": "You leave everything as you found it, with a note under the pot.",
            "mild_failure": "The pencil goes through the paper. It says 'Thank you for having'. It will have to do.",
            "failure": "There's nowhere to wash up. You dry the cups on your shirt, and they were cleaner before.",
            "critical_failure": "You break a cup. There's a shelf behind the tree with several hundred more. You leave the note and don't look back.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
