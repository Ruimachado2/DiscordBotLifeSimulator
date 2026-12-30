# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   goose_lodger_postcard [home_life/goose_postcard.py]: read_the_notice_out_loud, find_it_somewhere_better on a win (in 10 to 25 days), if its conditions hold
# --- End of story links ---

# A chance to get the goose lodger out for good.

EVENT = {
    "id": "goose_lodger_notice",
    "title": "Notice to Quit",
    "weight": 4,
    "conditions": {"flags": ["goose_lodger"]},
    "description": "Enough. You've written the goose a letter asking it to leave. It's sitting in your chair, wearing your slippers, waiting to see what you'll do with it.",
    "options": [
        {
            "label": "Read the notice out loud",
            "text_variants": [
                {
                    "conditions": {
                        "form": "vampire",
                    },
                    "mild_failure": "You point out that you're the one who needs inviting in, and nobody invited it. It doesn't see what that has to do with geese.",
                    "failure": "Nobody ever invited it in, you explain. It has never once needed that, and it eats the notice.",
                },
            ],
            "description": "Firmly, standing up.",
            "critical_success": "The goose bows, hands back your slippers, leaves a month's rent and goes.",
            "success": "It listens to the end, packs its little suitcase and waddles off.",
            "mild_success": "It leaves, slowly, with the slippers.",
            "mild_failure": "It corrects your spelling and stays.",
            "failure": "It eats the notice. Legally, you're not sure where that leaves you.",
            "critical_failure": "It serves you notice instead. You spend the night in the hall.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-goose_lodger"]},
            "money_lost": {"mild_success": "-XS"},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Find it somewhere better",
            "description": "There's a nice pond across town.",
            "critical_success": "The goose adores the pond, moves that afternoon and sends a postcard.",
            "success": "It inspects the pond, approves and moves out.",
            "mild_success": "It takes the pond, on condition that it keeps the slippers.",
            "mild_failure": "The pond is full. There's a waiting list.",
            "failure": "It hates the pond and walks home ahead of you.",
            "critical_failure": "It comes back with two friends from the pond who need somewhere to stay.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "sets": {"flags": ["-goose_lodger"]},
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Change the locks",
            "description": "While it's out getting a paper.",
            "critical_success": "It tries the door, shrugs and moves in with someone who deserves it.",
            "success": "The new lock holds. After an hour of honking, it gives up.",
            "mild_success": "It's out. It honks through the letterbox for a week, then stops.",
            "mild_failure": "It comes in through the window.",
            "failure": "You lock yourself out. The goose lets you in, for a fee.",
            "critical_failure": "It had a key cut before you did. You've paid for two sets.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"money": "-M", "stress": "+S"},
            "sets": {"flags": ["-goose_lodger"]},
        },
        {
            "label": "Let it stay",
            "description": "You've sort of got used to it.",
            "critical_success": "The goose is so touched that it does the washing up. Once.",
            "success": "You share a quiet cup of tea. It's almost nice.",
            "mild_success": "Nothing changes. At least the honking is friendly.",
            "mild_failure": "It takes this as permission to move into your room.",
            "failure": "It celebrates by having the forty friends round again.",
            "critical_failure": "It asks you to move into the shed.",
            "checks": {"happiness": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_goose_manners",
                                "option": "invite_them_in",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've had a whole delegation to tea and nothing got broken. One goose is easy. You share a quiet cup and it's almost nice.",
                    "failure": "You tell it you've had better-mannered geese in this house. It takes this personally and puts its feet on the table.",
                }
            ],
        },
        {
            "label": "Bake it something worth moving for",
            "description": "A loaf it can't refuse, delivered to a very nice pond.",
            "critical_failure": "It takes the loaf, and the oven.",
            "failure": "It eats the loaf in your chair and asks what's for pudding.",
            "mild_failure": "It likes it enough to stay for seconds.",
            "mild_success": "It follows the loaf out of the door and you shut it.",
            "success": "One sniff and it's packed. It moves to the pond with the bread.",
            "critical_success": "The whole flock is so moved that they'll think well of you for life.",
            "conditions": {
                "experiences": ["master_baker"],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["-goose_lodger"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_success": {"geese": "+1"},
            },
        },
        {
            "label": "Show it your ADEQUATE HUMAN card",
            "description": "You have this in writing.",
            "conditions": {
                "happened": [
                    {
                        "event": "camp_goose_manners",
                        "option": "accept_the_envelope",
                        "outcome": "success",
                    }
                ]
            },
            "critical_success": "It reads the card twice, bows, packs and leaves a little rent on the chair.",
            "success": "An adequate human has rights. It gathers its things and goes, with dignity.",
            "mild_success": "It goes, after holding the card up to the light for some time.",
            "mild_failure": "It wants to know what you've done lately that was adequate.",
            "failure": "It doesn't recognise the stamp and settles back into your chair.",
            "critical_failure": "It bites a corner off the card. You are now, officially, an ADEQUATE HUM.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"flags": ["-goose_lodger"]},
        },
    ],
}
