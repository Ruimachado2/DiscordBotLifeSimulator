# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_postie_warning [cast/postie_warning.py]: write_a_reply on a win (in 20 to 40 days)
# --- End of story links ---

# The reply the character wrote finally lands on their own mat.

EVENT = {
    "id": "cast_postie_your_reply",
    "title": "You Have One Letter, From You",
    "conditions": {
        "cast": {
            "postie": "met",
        },
    },
    "after": {
        "event": "cast_postie_warning",
        "option": "write_a_reply",
        "outcome": "win",
        "in_days": [
            20,
            40,
        ],
    },
    "once": True,
    "description": "{postie} knocks, looking pleased with herself. 'Delivery,' she says. It's the reply you wrote on the doorstep, gone all the way round and come out here, a bit dog-eared.",
    "options": [
        {
            "label": "Read it as if it's new",
            "description": "You were so wise, a few weeks ago.",
            "critical_success": "It's exactly what you needed, and there's a note folded inside that you'd forgotten. You cry a bit, nicely.",
            "success": "You're kinder to yourself than you remembered. It helps.",
            "mild_success": "It helps, though the doodle is baffling.",
            "mild_failure": "You can't read your own handwriting.",
            "failure": "You disagree with yourself, strongly.",
            "critical_failure": "It was written in a much better week than this one, and it shows.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "cast": {
                    "postie": "+1",
                },
                "gloom": "-2",
            },
        },
        {
            "label": "Thank {postie} with cake",
            "description": "She carried it the long way round.",
            "critical_success": "She's so touched that she tells you which raffle to enter. You do, and it pays.",
            "success": "{postie} says nobody ever thanks the middle of the journey.",
            "mild_success": "She takes it to eat on the round.",
            "mild_failure": "All you've got is half a packet of crackers.",
            "failure": "The cake is from a while ago. She can tell exactly how long.",
            "critical_failure": "She bites into it and loses a filling, somewhere next year.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "cast": {
                    "postie": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "postie": "-1",
                },
            },
        },
        {
            "label": "Put it away for a bad day",
            "description": "It'll keep. It's done it before.",
            "critical_success": "Knowing it's there is enough. You've rarely felt so steady.",
            "success": "It goes under the biscuit tin, and you feel prepared.",
            "mild_success": "You only peek at the first line.",
            "mild_failure": "You put it somewhere safe and can't think where.",
            "failure": "You use it as a coaster by mistake.",
            "critical_failure": "It goes through the wash. You spend the evening picking bits of it off your socks.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
