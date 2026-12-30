# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_power_cut_board_games [home_life/after_home_power_cut_board_games.py]: tell_ghost_stories on a win (in 2 to 8 days)
#   after_home_power_cut_board_games_badly [home_life/after_home_power_cut_board_games_badly.py]: tell_ghost_stories on a loss (in 2 to 8 days)
# --- End of story links ---

# The Power Cut

EVENT = {
    "id": "home_power_cut_board_games",
    "title": "The Power Cut",
    "description": (
        "The power has gone off across the whole street. No telly, no "
        "internet, no light, just candles and the board games cupboard.\n\n"
        "Two neighbours come round to borrow a candle, and bring everyone "
        "they know. Within an hour, the house has gone feral. Someone is building a "
        "fort out of sofa cushions. Someone has found a 1970s game called "
        "'Mortgage!' and is taking it very seriously."
    ),
    "options": [
        {
            "label": "Play 'Mortgage!' to win",
            "description": "Get on the property ladder. Ruthlessly.",
            "critical_success": "You win 'Mortgage!' with a property empire that covers the whole board. Everyone bows to you as the power comes back on.",
            "success": "You win, narrowly, after a tense three-hour game. You feel smug for days.",
            "mild_success": "You come second. You're happy with that, outwardly.",
            "mild_failure": "You go bankrupt on the first lap. You spend the rest of the evening as the bank.",
            "failure": "You flip the board in fury. Pieces are found down the back of the sofa for years.",
            "critical_failure": "You lose so badly that you have to sell your real bike to settle a debt nobody remembers agreeing to.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "{child} is made chief architect. The fort is cosy and impressive, and you all fall asleep in it.",
                    "failure": "{child} insists a fort needs a candle. It goes about as well as you'd think.",
                }
            ],
            "label": "Build the ultimate cushion fort",
            "description": "Every cushion. Every blanket. Every chair.",
            "critical_success": "Your fort is so magnificent that the rest of the street comes round to see it by torchlight. They bring biscuits and stories.",
            "success": "The fort is cosy and impressive. You all fall asleep in it, happy.",
            "mild_success": "The fort is solid until someone sneezes. Then it isn't.",
            "mild_failure": "The fort collapses the moment you get inside. You're trapped under the cushions until the morning.",
            "failure": "You use a candle for lighting inside the fort. It goes about as well as you'd think.",
            "critical_failure": "The fort becomes self-aware and won't let you out. It's quite cosy, but it demands tribute.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Tell ghost stories",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "manor_settled",
                        ],
                    },
                    "mild_success": "You tell them about the manor. Nobody believes you, and you were there.",
                    "success": "You tell them what really happened at the manor, in order. Nobody speaks for a long time. Best storyteller in the house.",
                    "critical_success": "You tell the manor story so well that a candle goes out by itself, politely, on cue.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_loft_box_reg",
                                "option": "put_it_back_and_respect_its_wishes",
                            },
                        ],
                        "not_happened": [{"event": "home_reg_now"}],
                    },
                    "mild_success": "You tell the one about the box marked REG. Everyone looks at the ceiling.",
                    "success": "You tell the one about the warm, ticking box in the loft. Then something ticks upstairs, and the screaming is superb.",
                    "failure": "You tell the one about Reg. Then the loft hatch creaks, and everyone sleeps in the same bed, including you.",
                },
            ],
            "description": "Torch under your chin. Spooky voice.",
            "critical_success": "Your ghost story is so good that a real ghost turns up to listen and stays to tell its own. It's the best night of the year.",
            "success": "Your story is scary and brilliant. Everyone screams at the right bit. You're the storyteller now.",
            "mild_success": "Your story is good, but the ending falls flat. Someone suggests you do the next one better.",
            "mild_failure": "You scare yourself so much you can't sleep without a torch for a week.",
            "failure": "Your story is so terrifying that everyone sleeps in the same bed and nobody gets any sleep.",
            "critical_failure": "The lights come back on at the scariest moment and you scream so loudly the neighbours call the police.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Go to bed early",
            "description": "It's dark. Bed is the obvious answer.",
            "critical_success": "You sleep for fourteen hours and wake up feeling ten years younger. The power cut was the best thing that ever happened.",
            "success": "An early night does you the world of good. You wake up fresh.",
            "mild_success": "You sleep well, though everyone else is noisy downstairs till 2 a.m.",
            "mild_failure": "You can't sleep without the hum of the fridge. You lie awake listening to the silence.",
            "failure": "You trip on the stairs in the dark and spend the night on the landing.",
            "critical_failure": "In the dark, you get into the wrong bed. It belongs to a visiting dog. The dog is in it. The dog is not pleased.",
            "checks": {"stress": -1, "health": 1},
            "difficulty": "easy",
            "effects": {"health": "+M", "stress": "-M"},
        },
        {
            "label": "Plug in the perpetual motion machine",
            "description": "It's been spinning in the shed since you built it.",
            "critical_failure": "It powers the whole street at once. Every bulb bursts and they all know whose shed it was.",
            "failure": "It spins off into the night with the extension lead. The power stays off.",
            "mild_failure": "It powers one lamp, loudly.",
            "mild_success": "Enough for the kettle and a lamp. Very civilised.",
            "success": "The lights come on. Yours is the only house with a telly, and it's full of happy neighbours.",
            "critical_success": "You light the whole street for the night and there's a collection for you in a biscuit tin.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {"success": {"neighbours": "+1"}},
            "conditions": {
                "happened": [
                    {
                        "event": "invent_perpetual_motion",
                        "option": "switch_it_on_properly",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
