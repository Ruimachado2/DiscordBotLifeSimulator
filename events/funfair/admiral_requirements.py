# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_hooked_on_ducks [funfair/hooked_on_ducks.py]: go_for_the_old_duck on extreme success (in 2 to 5 days)
# --- End of story links ---

# Admiral Has Requirements

EVENT = {
    "id": "fair_admiral_requirements",
    "title": "Admiral Has Requirements",
    "description": "Admiral, the goldfish from the hook-a-duck stall, has waited years for a worthy owner and has standards. This morning the gravel is arranged into the word BIGGER.",
    "after": {
        "event": "fair_hooked_on_ducks",
        "option": "go_for_the_old_duck",
        "outcome": "critical_success",
        "in_days": [
            2,
            5,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "once": True,
    "options": [
        {
            "label": "Buy him a bigger tank",
            "description": "With a little castle.",
            "critical_success": "Admiral inspects every corner, then spells THANK YOU in gravel. No fish has ever done that for anyone.",
            "success": "He swims one slow lap of honour. You've passed.",
            "mild_success": "He accepts the tank and says nothing about the castle, which is not a good sign.",
            "mild_failure": "He likes the tank but moves the castle every night.",
            "failure": "He won't leave the old bowl, which now sits inside the new tank.",
            "critical_failure": "The tank leaks all over the carpet, and Admiral watches you mop as though he expected it.",
            "effects": {
                "money": "-S",
                "happiness": "+M",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Take him back to visit the old duck",
            "description": "Perhaps he's homesick.",
            "critical_success": "The stallholder salutes him, and the old duck does two laps in his honour. You're given a bag of prizes nobody has ever won.",
            "success": "Admiral and the duck look at each other for a long while. He comes home content.",
            "mild_success": "The trip does him good, though the bus was too much for him.",
            "mild_failure": "The duck doesn't recognise him. It's an awkward few minutes.",
            "failure": "The bag springs a slow leak and you run the whole way home.",
            "critical_failure": "He tries to move back in, and you spend an hour fishing for your own fish.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Remind him who is in charge",
            "description": "It's a goldfish.",
            "critical_success": "You explain the household rules. Admiral considers them, then agrees to all but one.",
            "success": "He backs down, gracefully. The gravel says FINE.",
            "mild_success": "A draw. The gravel says HMM.",
            "mild_failure": "He turns his back on you for the evening.",
            "failure": "He refuses his flakes until you apologise.",
            "critical_failure": "He tells the neighbours' fish. You feel judged through several windows.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
