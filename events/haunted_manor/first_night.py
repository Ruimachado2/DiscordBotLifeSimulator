# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_the_letter [haunted_manor/the_letter.py]: accept_a_week_in_a_manor, read_the_small_print_first (next day); bin_the_letter on a loss (next day)
# May book:
#   manor_secret_room [haunted_manor/secret_room.py]: any option except shine_a_torch_and_shout_who_s_there (next day); shine_a_torch_and_shout_who_s_there on a win (next day)
# --- End of story links ---

# The Inherited Manor, part two (after manor_the_letter): the first night and
# Spindle, the ghost butler. Leads to manor_secret_room, unless the character
# flees the house.

EVENT = {
    "id": "manor_first_night",
    "title": "The First Night at Mallowmere",
    "description": (
        "Mallowmere Hall is enormous, damp and freezing, and every portrait follows "
        "you with its eyes. At three in the morning you're woken by the clink of "
        "cutlery.\n\n"
        "Downstairs, the dining table has been laid for one, with eleven forks. A "
        "tall, see-through man in a tailcoat stands beside it holding a silver tray, "
        "looking at you as if you're late."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Sit down and eat",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "ghost_bad_haunter",
                            }
                        ],
                    },
                    "success": "You've lived with a ghost before, so you simply pass the salt. Spindle, butler since 1801, is deeply impressed.",
                    "failure": "You mention that your last ghost wasn't fussy about finger bowls. Spindle has never been so insulted.",
                },
            ],
            "description": "It would be rude not to. Pick a fork. Any fork.",
            "critical_success": "You pick the right fork first time. 'Spindle,' says the ghost, bowing. 'Butler since 1801. At last, someone with manners.' He adores you.",
            "success": "You eat the soup with the soup spoon. The ghost introduces himself as Spindle, butler since 1801, and very nearly smiles.",
            "mild_success": "You get the fork wrong but say thank you nicely. Spindle, the ghost butler, decides you'll do. Only just.",
            "mild_failure": "You eat the soup with the fish fork. Spindle, the ghost butler, closes his eyes in pain and writes something in a little book.",
            "failure": "You drink the finger bowl. Spindle, the ghost butler, has never been so insulted in two hundred years, and he's been dead for most of them.",
            "critical_failure": "You put your elbows on the table and ask for ketchup. Spindle, the ghost butler, shatters every glass in the house and swears vengeance.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_ghost_friend"]},
            "failure_sets": {"flags": ["manor_ghost_cross"]},
            "followup": {"event": "manor_secret_room", "in_days": 1},
            "failure_followup": {"event": "manor_secret_room", "in_days": 1},
        },
        {
            "label": "Shine a torch and shout 'Who's there?'",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["declared_dead"],
                    },
                    "success": "'It's only me,' says the butler, Spindle. 'And you're on the list too, I hear.' You compare notes on being dead. It's a start.",
                    "failure": "Spindle says you have no business screaming, having been dead yourself. You go home anyway.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_stage_ghost",
                                "option": "go_up_and_look",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your last 'ghost' was an empty lighting box with mints in it. A real butler, Spindle, is a relief, and he drops his tray at how calm you are.",
                },
            ],
            "description": "Show this house who's in charge.",
            "critical_success": "'Spindle, the butler,' says the ghost, 'and there's no need to shout.' You chat until dawn. He's a dreadful snob, but good company.",
            "success": "The ghost, a butler called Spindle, is so startled he drops his tray. You both apologise. It's a start.",
            "mild_success": "Your torch flickers, but you hold your nerve long enough to learn his name: Spindle. He'll be back tomorrow. So will you.",
            "mild_failure": "The torch dies. Something says 'ahem' right in your ear. You run to the village in your pyjamas and never go back.",
            "failure": "You scream louder than any ghost ever could and run all the way home without stopping. The manor can rot.",
            "critical_failure_effects": {"health": -18},
            "critical_failure": "You leave through a closed window and spend the night in a hedge. Somebody else can have the moat.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["-manor_heir"]},
            "followup": {"event": "manor_secret_room", "in_days": 1},
        },
        {
            "label": "Hide under the duvet until morning",
            "description": "Ghosts can't get you under a duvet. Everyone knows that.",
            "critical_success": "You sleep very deeply. In the morning there's a full breakfast by the bed and a note: 'Spindle, butler. We shall speak later.'",
            "success": "Nothing gets under the duvet. In the morning, a note on the pillow says 'Breakfast is at eight. Spindle.'",
            "mild_success": "You doze off at five. A cold voice wishes you good morning at seven. Apparently his name is Spindle.",
            "mild_failure": "The duvet is gently but firmly removed and folded. A see-through butler called Spindle tuts at your pyjamas.",
            "failure": "Ice-cold hands tuck you in very tightly, all night. In the morning a ghost called Spindle asks if you slept well.",
            "critical_failure": "The bed makes itself with you still in it. A ghost butler called Spindle has to get you out at noon. He's not impressed.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "manor_secret_room", "in_days": 1},
            "failure_followup": {"event": "manor_secret_room", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_night_watch",
                                "option": "sit_up_all_night",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've had one night watch already and this time you're off duty. In the morning, a note: 'Breakfast is at eight. Spindle.'",
                }
            ],
        },
        {
            "label": "Ring a ghost-hunter from the parish magazine",
            "description": "'Ghosts Chased Away. No Ghost, No Fee (Some Fee).'",
            "critical_success": "The ghost-hunter turns up with a hoover and a colander. Spindle is so thrilled to have guests that he introduces himself and makes tea.",
            "success": "The ghost-hunter detects 'a very tidy presence'. Spindle, the ghost butler, appears to complain about his muddy boots. Now you've met.",
            "mild_success": "The ghost-hunter waves a crystal about and leaves with your money. Spindle, the ghost butler, appears just to say you were robbed.",
            "mild_failure": "The ghost-hunter hoovers the living-room curtains. Spindle, the ghost butler, is very angry, and blames you, which is fair.",
            "failure": "The ghost-hunter sprinkles salt all over the good carpet. Spindle, the ghost butler, will not forget this.",
            "critical_failure": "The ghost-hunter tries to suck Spindle into a hoover. Spindle swears revenge on you and every vacuum cleaner ever made.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"flags": ["manor_ghost_cross"]},
            "followup": {"event": "manor_secret_room", "in_days": 1},
            "failure_followup": {"event": "manor_secret_room", "in_days": 1},
        },
        {
            "label": "Compare notes, one dead to another",
            "description": "Professional courtesy.",
            "critical_failure": "Your jaw drops off into his soup. He takes it as an insult.",
            "failure": "You groan hello. He thinks you're mocking him.",
            "mild_failure": "He says you smell a bit too strong.",
            "mild_success": "A polite, slightly stiff chat about draughts.",
            "success": "You swap tips on staggering about and disappearing until breakfast. He's a friend.",
            "critical_success": "He has never been so understood. He lays a place for you, permanently.",
            "conditions": {
                "form": "zombie",
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["manor_ghost_friend"],
            },
            "failure_sets": {
                "flags": ["manor_ghost_cross"],
            },
            "followup": {
                "event": "manor_secret_room",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "manor_secret_room",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
