# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_mowers [roundabout_expedition/trip_mowers.py]: any option on a loss (next day)
# May book:
#   trip_middle [roundabout_expedition/trip_middle.py]: any option except go_home_and_have_a_bath on a win (next day)
# --- End of story links ---

# Roundabout expedition, only after a failure with the mowing team: the
# way back out. Trying again and winning leads to trip_middle; anything
# else ends the expedition.

EVENT = {
    "id": "trip_going_round",
    "title": "Round and Round",
    "description": "You're at the edge again. There's the kerb, and the arrow sign, and the bus. The driver isn't even shaking his head now. He just looks sad.\n\nYou can hear home from here. You could be in the bath in an hour. Behind you, a very long way in, there's the faint sound of a kettle.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_mowers",
        "outcome": "loss",
    },
    "options": [
        {
            "label": "Go back in",
            "description": "You heard that kettle.",
            "critical_success": "You walk straight in with your eyes shut, following the kettle. When you open them you're on mown grass.",
            "success": "You turn round without a word. The trees seem impressed. The path is there again, in a different place from before.",
            "mild_success": "You go back in. This time you don't look for the path, and there it is.",
            "mild_failure": "You get as far as the mossy cone. It's facing the other way. You decide it's a sign, and the expedition is over.",
            "failure": "You're in there until dark. When you come out it's the same afternoon. The expedition is over.",
            "critical_failure": "You go back in, and come out at once, on the far side, facing a garden centre. That's that. The expedition is over.",
            "checks": {
                "happiness": 1,
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-S",
            },
            "failure_sets": {
                "flags": [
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
        },
        {
            "label": "Follow whoever's still with you",
            "description": "They've got a better idea than yours.",
            "conditions": {
                "flags": [
                    "trip_company",
                ],
            },
            "critical_success": "They take your arm and walk you in as if it were a park. You wonder why you're the leader.",
            "success": "They simply ask the mowers the way, and say 'please'. You're on the path in minutes.",
            "mild_success": "'I left a trail,' they say. They might have mentioned it. You're back on the path.",
            "mild_failure": "They had an idea, but it was yours, from before. The expedition is over, and you share a taxi.",
            "failure": "They lead you with great confidence to the services. You have the bacon. The expedition is over.",
            "critical_failure": "Their better idea was the pub. You're there until closing. The expedition is over, and nobody brings it up.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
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
        },
        {
            "label": "Go home and have a bath",
            "description": "Some things are nicer to imagine.",
            "critical_success": "You have the best bath of your life and put the word 'explorer' on your library card anyway.",
            "success": "You sink in up to your ears. Somebody else will find the middle. You found the bubble bath.",
            "mild_success": "You have a long bath and go to bed. The expedition is over, and you're quite dry.",
            "mild_failure": "It's a good bath, but you keep saying 'we were so close' to the taps. The expedition is over.",
            "failure": "You lie in the bath and think of a kettle. The expedition is over, but you can't forget it.",
            "critical_failure": "You have a bath. There's a leaf in it. There's a leaf in every bath after that. The expedition is over.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "flags": [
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
            "failure_sets": {
                "flags": [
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
        },
    ],
}
