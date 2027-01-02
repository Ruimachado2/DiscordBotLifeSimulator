# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_summit [hedge_war/battle_summit.py]: any option except propose_a_truce, surrender on a win (next day)
# --- End of story links ---

# The War of the Wheelie Bins, the winning ending: the character is
# Chief of the Street (member_neighbours) whatever the roll.

EVENT = {
    "id": "battle_chief",
    "title": "Chief of the Street",
    "description": "It's official. There's a sash. It's made from recycling bags, sewn overnight, and it says CHIEF.\n\nThirty people who were throwing things at you on bin day are standing on the pavement, waiting to be told what to do. At the front, Mr Pemberton has his notebook open and his pencil licked.",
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
            "outcome": "win",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "hand_back_the_golden_tape_measure",
            "outcome": "win",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "call_your_witness_from_number_3",
            "outcome": "win",
            "in_days": 1,
        },
        {
            "event": "battle_summit",
            "option": "let_doreen_propose_you",
            "outcome": "win",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Give a gracious speech",
            "description": "No boasting. Well, a bit.",
            "critical_success": "They'll be quoting it for years. Somebody's already sewing you a second sash.",
            "success": "You're so generous about the losers that the losers cry.",
            "mild_success": "It's short and decent. There's clapping.",
            "mild_failure": "You thank the wrong people. They let it go, you being Chief.",
            "failure": "The sash slips over your mouth. You're still Chief.",
            "critical_failure": "You boast for half an hour. They're stuck with you, and they know it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "member_neighbours",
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
                    "neighbours": "+6",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Appoint Mr Pemberton your deputy",
            "description": "Keep your enemies busy.",
            "critical_success": "He takes off the ceremonial hat and offers it to you. Then he thinks better of it, but he did offer.",
            "success": "He's thrilled. A war's one thing, but being given a clipboard is another.",
            "mild_success": "He accepts. You get a salute, of a sort.",
            "mild_failure": "He accepts, but writes a complaint, in three copies.",
            "failure": "He accepts, then measures your hedge.",
            "critical_failure": "He takes over so completely that you need an appointment. You've still got the sash.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "member_neighbours",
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
                    "neighbours": "+6",
                },
                "cast": {
                    "neighbour": "+2",
                },
            },
        },
        {
            "label": "Declare a street party",
            "description": "Everyone brings a dish. No throwing it.",
            "critical_success": "It's the best party the road's ever had. People from two streets over are asking to be invaded.",
            "success": "There's bunting, dancing and a truce over the last sausage roll.",
            "mild_success": "It's a pleasant afternoon, and only one lid gets banged.",
            "mild_failure": "You pay for all the paper plates, and everyone brings quiche.",
            "failure": "It pours on the sausage rolls you paid for. Your sash, being made of bags, is fine.",
            "critical_failure": "A trifle's thrown. It goes on until dark. You preside over it, as Chief.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+XL",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-S",
                "mild_failure": "-XS",
            },
            "choice_sets": {
                "flags": [
                    "member_neighbours",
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
                    "neighbours": "+6",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Order every bin washed",
            "description": "Start as you mean to go on.",
            "critical_success": "They wash the bins, then the pavement, then your windows, without being asked.",
            "success": "Fourteen gleaming bins in a row. Power suits you.",
            "mild_success": "The street smells faintly of lemon. You're obeyed.",
            "mild_failure": "Some of them do it. Some of them say they have.",
            "failure": "They wash yours last, and badly.",
            "critical_failure": "They wash them all into your drain. But they did as they were told.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": 15,
            },
            "choice_sets": {
                "flags": [
                    "member_neighbours",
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
                    "neighbours": "+6",
                },
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
    ],
}
