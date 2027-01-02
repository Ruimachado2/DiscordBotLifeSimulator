# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_second_jigsaw [pub_life/second_jigsaw.py]: do_the_jigsaw on a win (in 5 to 14 days)
# --- End of story links ---

# Door Bolted, Curtains Drawn

EVENT = {
    "id": "pub_lock_in",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Door Bolted, Curtains Drawn",
    "description": "It's closing time, and the landlord has bolted the door with you inside. 'Nobody leaves,' she says, 'until we've finished the jigsaw.'",
    "options": [
        {
            "label": "Do the jigsaw",
            "description": "Two thousand pieces of sky.",
            "critical_success": "You place the final piece at dawn. It was in your ear. Everyone drinks to your health.",
            "success": "Done by midnight, and very satisfying.",
            "mild_success": "Finished apart from one piece, which may be up the chimney.",
            "mild_failure": "You've done the same corner three times.",
            "failure": "You force a piece and the landlord sees.",
            "critical_failure": "You knock the whole thing off the table at piece one thousand nine hundred and ninety.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "pub_lock_in", "option": "do_the_jigsaw", "outcome": "win"},
                        ],
                    },
                    "success": "Her jigsaws hold no fear for you now. Done by midnight, and very satisfying.",
                    "failure": "You've been at this table before and get cocky. You force a piece and the landlord sees.",
                },
            ],
        },
        {
            "label": "Lead a singalong",
            "description": "Morale matters.",
            "critical_success": "The jigsaw is forgotten in the finest night the Ferret has ever had.",
            "success": "Spirits lift and the pieces practically place themselves.",
            "mild_success": "A good sing, not much jigsaw.",
            "mild_failure": "Everyone knows a different song.",
            "failure": "The landlord bans singing and you with it, but you're still locked in.",
            "critical_failure": "A police officer knocks, and it's you who gets the fine.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": -110},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_microphone",
                                "option": "belt_out_a_power_ballad",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You open with your karaoke ballad. Spirits lift and the pieces practically place themselves.",
                    "failure": "You open with your karaoke ballad at one in the morning. The landlord bans singing, and you with it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_pirate_encore",
                                "option": "make_it_a_monthly_thing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You strike up the shanty from your pirate nights. The whole bar knows it and the pieces fly into place.",
                    "failure": "You strike up the shanty from your pirate nights. The landlord says once a month is plenty.",
                },
            ],
        },
        {
            "label": "Escape by the cellar",
            "description": "Past the barrels.",
            "critical_success": "You emerge through a hatch into the dawn, having found a purse on the way.",
            "success": "Out, home and in bed before anyone notices.",
            "mild_success": "You escape, smelling powerfully of bitter.",
            "mild_failure": "You go round in a circle and come up behind the bar.",
            "failure": "You fall into a tray of spilt beer.",
            "critical_failure": "You're stuck in the hatch until the beer lorry arrives.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"flags": ["mood_smells_of_fish"]},
        },
        {
            "label": "Ask Pib to find the pieces",
            "description": "He's good at losing things. Try the reverse.",
            "critical_success": "Pib turns up every lost piece since the pub opened, plus a ring and a small fortune in coins.",
            "success": "He finds the lot in under a minute, sulking all the while. Everyone goes home.",
            "mild_success": "He finds most of them, and hides one for old times' sake.",
            "mild_failure": "He adds pieces from a different jigsaw.",
            "failure": "He sets fire to the box lid.",
            "critical_failure": "He swaps the jigsaw for the landlord's glasses and she blames you.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "conditions": {
                "flags": [
                    "demon_haunting",
                ],
            },
        },
    ],
}
