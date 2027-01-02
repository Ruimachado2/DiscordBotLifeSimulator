# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   super_banshee_warning [supernatural/banshee_warning.py]: invite_her_in_for_tea on a win (in 5 to 18 days)
# --- End of story links ---

# The Banshee Next Door

EVENT = {
    "id": "super_banshee_bin_day",
    "faction": "neighbours",
    "stages": ["adult", "senior"],
    "title": "The Banshee Next Door",
    "description": "The new neighbour is a banshee. Traditionally, banshees wail to warn of doom. This one mostly wails about bin day, the recycling rules and the state of the hedge.\n\nIt's 6 a.m. She's wailing at your recycling box. Loudly. In a sad tune.",
    "options": [
        {
            "label": "Sort your recycling properly",
            "description": "Glass on the left. Cardboard flattened.",
            "critical_success": "Your recycling is so perfect she wails a short song of joy. The whole street gets the best sleep in years.",
            "success": "She inspects the box, nods and floats off. Silence. Glorious silence.",
            "mild_success": "She approves of the glass but wails softly about a crisp packet for an hour.",
            "mild_failure": "You flatten every box, but she still finds a yoghurt pot with the foil on. The wailing gets much higher.",
            "failure": "She wails so loudly every window on the street cracks. Your recycling is fine. Your windows are not.",
            "critical_failure": "She wails a prophecy: your recycling will never be good enough. It turns out to be true.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-M"},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Wail back",
            "description": "If she can wail, so can you.",
            "critical_success": "Your wail is magnificent. She's so impressed she asks you to join her choir. It performs at funerals and weddings, sometimes both.",
            "success": "You hold the note longer than her. She bows, defeated, and moves her wailing to Thursdays only.",
            "mild_success": "It turns into a duet. It's not bad, actually. The neighbours disagree.",
            "mild_failure": "You wail, she wails, the dog next door wails. Nobody wins, especially your throat.",
            "failure": "You lose your voice for a week. She doesn't lose hers at all.",
            "critical_failure": "You wail so hard you summon three more banshees. They're all very keen on the recycling.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "sing_a_power_ballad",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You held a power ballad through a gale on the night ferry. You hold the note longer than her, and she bows.",
                    "failure": "You try your night ferry voice. It comes out as a squeak, and she records it.",
                }
            ],
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Invite her in for tea",
            "description": "Maybe she's just lonely.",
            "critical_success": "She cries happy tears into her tea. She becomes a firm friend and wails only to warn you about parking wardens.",
            "success": "She's lovely over a cuppa, and only wails once, at the custard creams.",
            "mild_success": "She drinks the tea, eats every biscuit and wails a bit on the way out, but more quietly.",
            "mild_failure": "She wails into your best teapot. It has never poured properly since.",
            "failure": "She stays for nine hours, wailing about her ex. Her ex was a lighthouse.",
            "critical_failure": "She moves in. Not into your house exactly, more into your walls.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_reaper_wrong_door",
                                "option": "invite_him_in_for_a_cuppa",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'You've had Himself round,' she says, sniffing the cup. 'We're in the same line of work.' She only wails once, politely.",
                    "failure": "She spots the cup Death used and wails for nine hours about how HE never calls her.",
                }
            ],
            "critical_failure_effects": {"stress": 25, "happiness": -20},
        },
        {
            "label": "Buy earplugs",
            "description": "The coward's way. The comfortable way.",
            "critical_success": "The earplugs are so good you sleep through the wailing, a thunderstorm and an entire bin lorry.",
            "success": "Bliss. You can still hear her, faintly, but it's almost soothing.",
            "mild_success": "They block most of it, but banshee wails are designed to get through things.",
            "mild_failure": "They don't fit. You look silly and still hear every note.",
            "failure": "The wail goes straight through them and rattles your teeth.",
            "critical_failure": "She takes it personally and starts wailing through your letterbox instead.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+XS", "money": "-XS"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Have Gerald moan back",
            "description": "He's had lessons.",
            "critical_success": "Gerald moans as loud as he can. The banshee drops her bin lid, asks who trained him, and they start a choir that only rehearses somewhere else.",
            "success": "Gerald moans in a lower key. She's charmed and takes it indoors.",
            "mild_success": "He manages one 'woo' and she's too surprised to carry on.",
            "mild_failure": "He apologises halfway through.",
            "failure": "They do a duet, at six, under your window.",
            "critical_failure": "She recruits him. He wails about your recycling now too.",
            "conditions": {
                "happened": [
                    {
                        "event": "ghost_bad_haunter",
                        "option": "give_him_haunting_lessons",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
