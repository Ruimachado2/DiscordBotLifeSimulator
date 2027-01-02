# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_rail_replacement_bus [work/after_work_rail_replacement_bus.py]: walk_it on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Replacement Bus

EVENT = {
    "id": "work_rail_replacement_bus",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Replacement Bus",
    "description": (
        "The trains to work have been cancelled because of 'a leaf of unusual size'. There is a replacement bus. It's already full, it smells of wet coats and the driver is eating a pasty with great calm.\n\nYou have a nine o'clock meeting and you have plenty of time. For now."
    ),
    "options": [
        {
            "label": "Squeeze onto the bus",
            "description": "Be part of the crowd.",
            "critical_success": "You get a seat, a window and a chat with a very kind woman who happens to know your boss. You arrive early and in a great mood.",
            "success": "It's crowded but quick. You get to work on time with a nice crumpled-coat look.",
            "mild_success": "You stand all the way, clutching a pole and someone's elbow. You arrive on time, a bit shaken.",
            "mild_failure": "The bus takes a long scenic route through three villages. You arrive late, slightly carsick and with a stranger's shopping bag.",
            "failure": "The bus breaks down at a roundabout. You wait in the drizzle, looking at a pasty wrapper on the road.",
            "critical_failure": "You get on the wrong replacement bus and end up in a retail park forty miles away. You stay there for an unhappy hour.",
            "checks": {"social": 1},
            "effects": {"stress": "+XS", "happiness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_shelter_queue",
                                "option": "argue_your_case",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The shelter once found in your favour and word travels. They make room and you get to work on time.",
                    "mild_failure": "Someone who lost to you at the shelter is driving. The bus takes the scenic route through three villages.",
                },
            ],
        },
        {
            "label": "Walk it",
            "description": "It's only seven miles. Probably.",
            "critical_success": "The walk is glorious. You see foxes, mist and a cheerful man selling flowers. You arrive glowing and early.",
            "success": "A brisk walk and a good podcast. You arrive on time and feel annoyingly smug.",
            "mild_success": "You arrive late, damp, and with a blister, but you feel proud of the whole thing.",
            "mild_failure": "A hill appears that nobody mentioned. You get there late and sit in your meeting breathing heavily.",
            "failure": "It rains, you take a wrong turn and end up in a field of confused sheep. You email work from there.",
            "critical_failure": "You walk the seven miles in the wrong direction, then catch a train back to where you started. It's now lunchtime.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-XS"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "bus_bus_strike_day", "option": "walk_it", "outcome": "win"}
                        ]
                    },
                    "success": "Your legs remember all that walking on the strike day. You arrive on time and feel annoyingly smug.",
                    "failure": "The strike day made you too sure of yourself. You take a wrong turn and end up in a field of confused sheep.",
                },
            ],
        },
        {
            "label": "Work from the station cafe",
            "description": "Tea, laptop and a view of a cancelled departures board.",
            "critical_success": "The cafe has fast wifi and a very kind owner. You do your best work in months and the owner gives you a free bun.",
            "success": "You settle in, get a lot done and nobody can tell you aren't in the office. The bun is excellent.",
            "mild_success": "The wifi is slow and the tea is weak, but you get a fair morning's work done.",
            "mild_failure": "A pigeon in the cafe sits on your laptop, then your head, then your sandwich. You keep working, bravely.",
            "failure": "You spill tea on your laptop and spend an hour drying it with the hand dryer in the toilets.",
            "critical_failure": "You join a video call and your camera is pointing at a large, uncovered tray of sausage rolls. Everyone is very quiet.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Phone in sick-ish",
            "description": "Call the boss and say it's 'a leaf thing'.",
            "critical_success": "Your boss laughs, says 'say no more' and gives you the rest of the morning off. You go home to a perfect, quiet, happy tea.",
            "success": "Your boss understands, sort of, and you work from the sofa with a cup of tea and a clear conscience.",
            "mild_success": "You're allowed to work from home, though your boss asks if the leaf was 'the really big one'.",
            "mild_failure": "Your boss doesn't believe a word and gives you a long, thoughtful silence, then lets it go.",
            "failure": "You're told the whole office got in fine, and that your story is 'interesting'. You get an extra task.",
            "critical_failure": "Your boss turns out to be stuck in the same leaf-based delay, sitting two rows behind you on the bus. You wave.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Drive yourself in",
            "description": "You did learn, after all.",
            "critical_success": "Clear roads, a parking space by the door and three grateful colleagues picked up on the way. They chip in for petrol.",
            "success": "You drive easily past the replacement bus and arrive with time for a coffee.",
            "mild_success": "You get there on time, after a long search for somewhere to park.",
            "mild_failure": "A leaf of unusual size is also across the road. You're a bit late.",
            "failure": "You follow the replacement bus by mistake and tour every village on the route.",
            "critical_failure": "You park on the leaf. The leaf does not like it.",
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_new_driver",
                                "option": "take_the_wheel_yourself",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After a whole bus, your own car feels lovely and comfy. You drive past the replacement bus and arrive with time for a coffee.",
                    "critical_failure": "You've driven a bus, you tell yourself, just before parking on the leaf.",
                },
            ],
        },
    ],
}
