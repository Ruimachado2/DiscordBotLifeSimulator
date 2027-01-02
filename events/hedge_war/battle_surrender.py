# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_summit [hedge_war/battle_summit.py]: any option except propose_a_truce, surrender on a loss (next day); surrender (next day)
# --- End of story links ---

# The War of the Wheelie Bins, the losing ending: after a failed claim
# or a surrender at the summit.

EVENT = {
    "id": "battle_surrender",
    "title": "Terms of Surrender",
    "description": "The terms arrive on two sides of laminate. You're to wash the Committee's bins, admit that the hedge was too high, whichever hedge he means, and stand on the pavement while Mr Pemberton puts on the hat and reads it all out.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_summit",
            "option": "claim_the_street",
            "outcome": "loss",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "hand_back_the_golden_tape_measure",
            "outcome": "loss",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "call_your_witness_from_number_3",
            "outcome": "loss",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "let_doreen_propose_you",
            "outcome": "loss",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "surrender",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Do it with good grace",
            "description": "Head up. Rubber gloves on.",
            "critical_success": "He's so impressed by your bins that he invites you to tea, and pours it himself.",
            "success": "You do it so cheerfully that the Committee comes out to help.",
            "mild_success": "You scrub, he nods, and that's the end of the war.",
            "mild_failure": "It takes all day and you smell of it all week. But it's done.",
            "failure": "You wash them all. He finds a mark on each.",
            "critical_failure": "You fall in the last bin. They're very nice about it, which is worse.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "fitness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+3",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Mutter all the way through",
            "description": "You signed up to wash, not to like it.",
            "critical_success": "One of yours is so good that he snorts, and lets you off the last six bins.",
            "success": "You get some very good ones in under your breath and feel much better.",
            "mild_success": "You mutter, you scrub, it's over.",
            "mild_failure": "He pretends not to hear. So do you.",
            "failure": "Your muttering echoes beautifully inside a wheelie bin.",
            "critical_failure": "He hears every word and reads the terms again from the top.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+3",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Ask for one small mercy",
            "description": "Anything but the pavement in your slippers.",
            "critical_success": "He looks at you a long time, then tears the terms up, or tries to. It's laminated. He means it, though.",
            "success": "He lets you off the reading and half the bins.",
            "mild_success": "He lets you off the reading out.",
            "mild_failure": "You're allowed a coat.",
            "failure": "'Noted,' he says, and changes nothing.",
            "critical_failure": "He adds a clause: slippers compulsory.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "-battle_declared",
                    "-battle_ally_doreen",
                    "-battle_ally_sue",
                    "-battle_ally_maurice",
                    "-battle_hose",
                    "-battle_armour",
                    "-battle_scones",
                    "-battle_catapult",
                    "-battle_trophy",
                    "-battle_double_agent",
                    "-battle_overrun",
                    "-battle_won",
                    "-battle_hero",
                ],
                "rep": {
                    "neighbours": "+3",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
    ],
}
