# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_lawn_contest [neighbours/after_neighbour_lawn_contest.py]: recruit_the_snails on a win (in 2 to 8 days)
#   after_neighbour_lawn_contest_badly [neighbours/after_neighbour_lawn_contest_badly.py]: recruit_the_snails on a loss (in 2 to 8 days)
# --- End of story links ---

# Lawn in Bloom

EVENT = {
    "id": "neighbour_lawn_contest",
    "stages": ["adult", "senior"],
    "title": "Lawn in Bloom",
    "description": (
        "The street's 'Lawn in Bloom' contest is on Saturday. Your "
        "neighbour Norris has won for eleven years. Last night you saw him "
        "creeping round your garden with a bucket of snails.\n\n"
        "The snails are now on your lawn. They're wearing tiny backpacks. "
        "Norris denies everything, with a smile."
    ),
    "options": [
        {
            "label": "Garden better than him",
            "key": "out_garden_him",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "disaster_snails",
                        ],
                    },
                    "mild_success": "The snails from your kitchen are a problem too. It ends in a draw, because of a rule.",
                    "failure": "Your kitchen snails come out to welcome Norris's. The judges flee.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_creeping_extension",
                                "option": "make_friends_with_the_extension",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The bench that grew from your neighbour's building work wins the judges over. Norris shakes your hand and goes home to cry.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_giant_marrow",
                                "option": "pick_it_up_to_judge",
                                "outcome": "critical_failure",
                            }
                        ]
                    },
                    "failure": "One of the judges grows giant vegetables and still remembers what happened to theirs. You never stood a chance.",
                },
            ],
            "description": "Three days. One lawn. No sleep.",
            "critical_success": "Your lawn is so perfect the judges lie down on it. You win, and Norris quietly hands over his trophy.",
            "success": "You win by a blade of grass. Norris shakes your hand, then goes home and cries into his flowers.",
            "mild_success": "You come second. Norris wins again, but this time he looks worried.",
            "mild_failure": "You water the lawn so much it becomes a muddy swamp. A duck moves in.",
            "failure": "You use the wrong plant food. The grass turns bright blue and the judges are frightened.",
            "critical_failure": "Your lawnmower runs away down the hill, mows Norris's lawn into the shape of a rude word and finishes in his greenhouse, which you pay for. He wins on sympathy.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "critical_failure_effects": {"stress": 25},
            "money_lost": {"critical_failure": -120},
        },
        {
            "label": "Recruit the snails",
            "description": "Win them over. Snails can be turned.",
            "critical_success": "The snails switch sides and eat Norris's prize roses overnight. You win, and keep the snails as an elite squad.",
            "success": "You feed the snails lettuce and they go home to Norris's garden. His lawn is a disaster. Revenge is slow but sweet.",
            "mild_success": "Half the snails switch sides. It's a snail civil war. Both lawns look a bit sad.",
            "mild_failure": "The snails take your lettuce and stay put. They're eating your flowers now too.",
            "failure": "Norris sends more snails. Bigger ones. One of them is the size of a cat.",
            "critical_failure": "The snails form a union and demand better lettuce. They picket your front door in tiny hats.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Report Norris to the judges",
            "key": "report_gerald_to_the_judges",
            "description": "Sabotage is cheating.",
            "critical_success": "The judges search Norris's shed and find eleven years of bills for snails. He's banned for life and you win.",
            "success": "Norris is disqualified and the snails are rehomed. You come a very respectable third.",
            "mild_success": "Norris gets a warning and a small fine. You feel better, mostly.",
            "mild_failure": "The judges are Norris's cousins. They're 'looking into it' over tea at Norris's.",
            "failure": "Norris produces a snail lawyer. Nobody's sure what that means, but you lose.",
            "critical_failure": "The judges disqualify you for 'excessive snails on lawn'. Norris is given a medal for honesty.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Cover the whole lawn in stone",
            "key": "pave_the_whole_lawn",
            "description": "No lawn, no problem.",
            "critical_success": "Your stone yard is gorgeous. The judges create a new 'Best Patio' prize on the spot, just for you.",
            "success": "You'll never mow again. You sit on your patio and watch Norris sweat over his lawn. Bliss.",
            "mild_success": "The stone yard is nice but it gets very hot. You fry an egg on it once.",
            "mild_failure": "The paving is uneven. Your chairs slide gently into the hedge.",
            "failure": "The snails love the stone yard. They're everywhere now, sunbathing.",
            "critical_failure": "The builders cover your bike with stone by mistake. It's part of the ground now.",
            "checks": {"stress": -1},
            "effects": {"money": "-M", "stress": "-L"},
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Use the snail peace deal",
            "key": "invoke_the_snail_treaty",
            "description": "You know a king.",
            "critical_failure": "The king takes your side so fiercely that no lawn on the street survives, starting with yours.",
            "failure": "The king says your peace deal was about gardens, not contests, and keeps your garden.",
            "mild_failure": "The king sends three knights. They arrive on Sunday.",
            "mild_success": "The king orders Norris's snails to go home. You come a good second.",
            "success": "The royal court polishes every blade of your grass overnight. You win.",
            "critical_success": "The judges have never seen such a silvery shine. You win the cup, the cash and a crown of chives.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "disaster_fight_the_snails",
                        "option": "negotiate_with_the_snail_king",
                        "outcome": "win",
                    },
                ],
            },
        },
        {
            "label": "Put the street on snail patrol",
            "description": "A Chief doesn't pick up snails personally.",
            "critical_success": "The whole street weeds, trims and marches the snails home. The judges have never seen a lawn like it.",
            "success": "Norris is met at your gate by six neighbours with torches. Your lawn wins.",
            "mild_success": "Your lawn's guarded all night and comes a good second.",
            "mild_failure": "They get most of the snails. The snails keep the backpacks.",
            "failure": "Half the patrol turns out to be loyal to Norris. They bring more snails.",
            "critical_failure": "The patrol tramples the lawn flat. Norris wins for the twelfth year.",
            "key": "member_street_snail_patrol",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
