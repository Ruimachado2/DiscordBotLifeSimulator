# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_great_battle [hedge_war/battle_great_battle.py]: any option (next day)
# May book:
#   battle_chief [hedge_war/battle_chief.py]: any option except propose_a_truce, surrender on a win (next day), if its conditions hold
#   battle_surrender [hedge_war/battle_surrender.py]: any option except propose_a_truce, surrender on a loss (next day); surrender (next day), if its conditions hold
#   battle_truce [hedge_war/battle_truce.py]: propose_a_truce (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part eleven: the street meets. Claiming
# the street leads to battle_chief on a success and battle_surrender on a
# failure; what happened earlier opens easier claims.

EVENT = {
    "id": "battle_summit",
    "title": "The Street Summit",
    "description": "The village hall. A trestle table, a tea urn and both sides in their least damaged cardigans. There's custard creams down the middle, and nobody will take the first.\n\nMr Pemberton stands. 'This street,' he says, 'needs somebody in charge.' He looks at himself in the urn. Then everybody looks at you.\n\nBy the hall's count: {war_record}.",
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
            "event": "battle_great_battle",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Claim the street",
            "description": "'I'll do it. I'll do it better.'",
            "critical_success": "You speak for two minutes and they're on their feet. Mr Pemberton takes off his hat.",
            "success": "They listen, grumble and vote you in.",
            "mild_success": "You only just win on a show of hands. One of the hands is a gnome's.",
            "mild_failure": "You lose your place after 'friends'. The room votes you down, kindly.",
            "failure": "You're booed by a woman you thought was on your side.",
            "critical_failure": "You stand on the table to say it. The table isn't happy, and nor is the room.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_hero",
                        ],
                    },
                    "success": "They saw you on bin day. You barely have to open your mouth before the hands go up.",
                },
                {
                    "conditions": {
                        "flags": [
                            "battle_won",
                        ],
                    },
                    "success": "You won, and they know it. They grumble, and vote you in.",
                },
                {
                    "conditions": {
                        "flags": [
                            "battle_declared",
                        ],
                    },
                    "success": "'This one declared properly,' somebody says, 'with a seal.' That settles it.",
                },
            ],
        },
        {
            "label": "Hand back the Golden Tape Measure",
            "description": "With both hands, in front of everyone.",
            "critical_success": "He measures you with it, writes down the answer and says 'Exactly right'. The vote's a formality.",
            "success": "He's so moved that he proposes you himself.",
            "mild_success": "He takes it, checks it and says you may as well have a go at being in charge.",
            "mild_failure": "It's bent. He measures the bend and votes against you.",
            "failure": "It's got jam on it. The silence is dreadful.",
            "critical_failure": "You pull it out too fast and it whips the vicar.",
            "conditions": {
                "flags": [
                    "battle_trophy",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Call your witness from number 3",
            "description": "She's got the minutes. All of them.",
            "critical_success": "By the second page the Committee has resigned and is begging you to take over.",
            "success": "It turns out he'd voted himself Chairman for life, alone, in a garage. You're in.",
            "mild_success": "She reads enough of the Committee's minutes to tip the vote your way.",
            "mild_failure": "She whispers. Nobody past the urn hears a word.",
            "failure": "The dog eats the evidence.",
            "critical_failure": "She reads out your own notes by mistake.",
            "conditions": {
                "flags": [
                    "battle_double_agent",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Let Doreen propose you",
            "description": "Sit still. Look humble.",
            "critical_success": "Doreen's speech gets huge applause. Somebody wants to name a bench after you.",
            "success": "Doreen says one sentence with her arms folded, and not one person dares keep their hand down.",
            "mild_success": "It's a short speech, but it's just enough.",
            "mild_failure": "Doreen says you're 'not as bad as some'. It isn't enough.",
            "failure": "Doreen gets going on Mr Pemberton and forgets to mention you.",
            "critical_failure": "Doreen's speech turns into one about an unreturned cake tin. Yours.",
            "conditions": {
                "flags": [
                    "battle_ally_doreen",
                ],
            },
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
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_scones",
                        ],
                    },
                    "success": "Doreen rests one scone on the table and proposes you. You win.",
                },
            ],
        },
        {
            "label": "Propose a truce",
            "description": "Nobody in charge. Everybody's bins where they belong.",
            "critical_success": "It passes without a single change, a thing never before seen in this hall.",
            "success": "Both sides cheer, very quietly, so as not to seem keen.",
            "mild_success": "A truce it is. Somebody takes the first custard cream.",
            "mild_failure": "It passes, with forty changes about hedges.",
            "failure": "They argue until midnight and you give away more than you meant. It's still a truce.",
            "critical_failure": "You propose it, sit down and miss the chair. Still, they accept, mostly from pity.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Surrender",
            "description": "You're tired. You'd like your milk back.",
            "critical_success": "He's so touched that he offers you back your own bin, washed.",
            "success": "You surrender so nicely that somebody starts to cry.",
            "mild_success": "You give in gracefully. There are terms.",
            "mild_failure": "You surrender to the wrong man, who accepts.",
            "failure": "You surrender, and he makes you say it again, louder.",
            "critical_failure": "You wave your white flag into the tea urn.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "-S",
                "social": "-S",
            },
        },
    ],
}
