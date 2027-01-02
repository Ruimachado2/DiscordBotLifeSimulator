# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   spider_villain_pitch [mutant_spider/villain_pitch.py]: any option (in 6 days)
# May book:
#   spider_beige_new_colour [mutant_spider/beige_new_colour.py]: any option except stay_in_bed on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Beige Menace Returns
# Follow-up to spider_villain_pitch: he's back, and he's got the town clock.

EVENT = {
    "id": "spider_beige_rematch",
    "followup_only": True,
    "title": "The Beige Man Returns",
    "description": (
        "At midnight the town clock strikes thirteen. Up on the clock "
        "face, a figure in a beige cape is painting over the numbers.\n\n"
        "'When it strikes fourteen,' he booms through a beige megaphone, "
        "'the whole town turns beige. Forever!' It's not clear how that "
        "works. Nobody wants to find out."
    ),
    "options": [
        {
            "label": "Swing up and stop the clock",
            "description": "Grab the minute hand. Hold on tight.",
            "critical_success": "You web the clock hands together, catch the Menace mid-air and hang him from the town sign. Mayor {mayor} gives you the key to the town.",
            "success": "You stop the clock just in time. The Menace flees across the rooftops, cape flapping.",
            "mild_success": "You stop the clock, but it's now stuck at thirteen o'clock. The town gets used to it.",
            "mild_failure": "The minute hand sweeps you off the clock face into the bandstand. The Menace gets away.",
            "failure": "The clock strikes and the bell knocks you flat. The town hall is beige. You ache all over.",
            "critical_failure": "The minute hand catches your cape and spins you round until morning. The whole town watches over breakfast.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L", "health": "-S"},
            "failure_effects": {"health": -30, "happiness": -15},
            "standing": {"critical_success": {"council": "+2"}},
            "deadly": "Hit by the big hand of the town clock while being a hero",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "join_him_just_for_the_dental_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You stop the clock just in time. 'But I gave you a dental plan!' the Menace wails, and flees across the rooftops.",
                    "failure": "The clock strikes and the bell knocks you flat. The Beige Man leans over you and says he will mention this at your yearly work review.",
                }
            ],
        },
        {
            "label": "Cut the power to the clock",
            "description": "Find the fuse box. Be clever about it.",
            "critical_success": "You turn off the power and his megaphone stops in the middle of his boasting. He climbs down, sulking, and gives himself up.",
            "success": "The clock stops dead. The Menace stamps his foot and leaves.",
            "mild_success": "The clock stops, and so do all the streetlights. Everyone gets home in the dark, but not beige.",
            "mild_failure": "You flip the wrong switch and turn on the town's Christmas lights. In June.",
            "failure": "You get a nasty shock from the fuse box. Your hair stands up for a week.",
            "critical_failure": "You fuse the whole town's electricity. The Menace escapes and the council sends you the bill.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-M", "money": "-S"},
            "standing": {"critical_failure": {"council": "-2"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "join_him_just_for_the_dental_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You still have your beige pass, so you walk in and pull the plug. The Menace stamps his foot and asks for the pass back.",
                    "failure": "You get a nasty shock from the fuse box. The Menace shouts down that the dental plan doesn't cover it.",
                }
            ],
        },
        {
            "label": "Rally the town to paint it back",
            "description": "If he beiges it, you'll colour it in.",
            "critical_success": "The whole town turns out with brushes. By dawn everything is brighter than it ever was. The Menace retires in shame.",
            "success": "A night of painting together. The town ends up happier, and much more purple.",
            "mild_success": "People help, but it's a bit patchy. Half the high street is now orange.",
            "mild_failure": "Only your neighbour turns up, with one tin of cream paint. That is hardly any better.",
            "failure": "Nobody comes. You paint the town hall alone and fall asleep in a paint tray.",
            "critical_failure": "The Menace swaps your paint for beige. You spend all night making the town beiger.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "join_him_just_for_the_dental_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've painted for him, so you know exactly how he hates purple. By dawn there's a great deal more of it.",
                    "failure": "Nobody comes. They've all seen you carrying his roller. You paint the town hall alone and fall asleep in a paint tray.",
                }
            ],
        },
        {
            "label": "Stay in bed",
            "description": "Someone else can save the town this time.",
            "critical_success": "The Beige Man slips on his own paint and sticks to the clock. The council find him in the morning. You slept brilliantly.",
            "success": "The clock strikes fourteen and nothing happens. It was all a bluff. You had a lovely sleep.",
            "mild_success": "You sleep through it. In the morning only the town hall is beige. It suits it.",
            "mild_failure": "You wake up and your house is beige. Only your house. It feels personal.",
            "failure": "The whole street is beige by morning. Everyone knows you were supposed to stop it.",
            "critical_failure": "You wake up beige. Your sheets are beige. Your houseplants are beige. The Menace has left a thank-you note.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "join_him_just_for_the_dental_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The clock strikes fourteen and nothing happens. You knew it was a bluff: you were in the meeting. You had a lovely sleep.",
                    "failure": "The whole street is beige by morning. Everyone knows who you've been working for, and assumes the worst.",
                }
            ],
        },
        {
            "label": "Call in the pigeons",
            "description": "They've had your crusts. Time to collect.",
            "conditions": {
                "happened": [
                    {
                        "event": "spider_pigeon_protection",
                        "option": "pay_them_in_crusts",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Four hundred pigeons arrive at once. The Beige Menace is no longer beige. The town gives you a medal and the boss pigeon takes half.",
            "success": "The pigeons mob the clock face until he drops his paintbrush and flees. Your crusts were well spent.",
            "mild_success": "They drive him off, then decorate the clock in their own way.",
            "mild_failure": "They want more bread first. Negotiations are slow.",
            "failure": "He's brought breadcrumbs. They've changed sides.",
            "critical_failure": "They attack the only thing on the roof that isn't beige. It's you.",
            "effects": {"happiness": "+L", "social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"health": "-S", "stress": "+M"},
        },
    ],
}
