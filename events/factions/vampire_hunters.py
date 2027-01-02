# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_vampire_grudge [factions/after_faction_vampire_grudge.py]: garlic_everything on a win (in 2 to 8 days)
# --- End of story links ---

# Trouble: the vampires hate the character.

EVENT = {
    "id": "faction_vampire_grudge",
    "title": "Something Is Following You",
    "description": "For three nights now, something has been following you home. A shadow that doesn't match anything. A flutter of wings. The smell of very old cologne.\n\nThe vampires haven't forgiven you.",
    "faction": "vampires",
    "conditions": {"rep": {"vampires": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Garlic everything",
            "description": "Old methods are popular for a reason.",
            "critical_success": "You turn your home into a garlic fortress. The shadow gives up, and you have never eaten better.",
            "success": "Garlic on every window. The shadow stays outside. You stay inside. You smell incredible, in a bad way.",
            "mild_success": "The garlic works, mostly. Your neighbours complain, the vampires sulk.",
            "mild_failure": "You run out of garlic on the fourth night. The shadow waits.",
            "failure": "It turns out to be a vampire who loves garlic. He's delighted. He moves in.",
            "critical_failure": "You fall asleep in the garlic. You wake up with two small marks on your neck and a terrible headache.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": -20, "social": "-S"},
            "standing": {"mild_success": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "faction_vampire_invitation"}]},
                    "mild_success": "The garlic works, mostly. The vampires, who remember inviting you round, are personally hurt. Your neighbours complain about the smell.",
                },
            ],
        },
        {
            "label": "Go to the castle and apologise",
            "description": "Face them. There may be dark organ music.",
            "critical_success": "Your apology is so heartfelt that the Count cries actual tears of blood. He forgives you. You're friends again.",
            "success": "The vampires accept your apology, coldly. The shadow stops following you.",
            "mild_success": "They listen, they sigh, and they say they'll think about it. For a century, probably.",
            "mild_failure": "Halfway through your apology, the sun comes up and everyone goes to bed. Nothing is resolved.",
            "failure": "They laugh at your apology. For a long time. In a way that echoes.",
            "critical_failure": "You knock on the wrong coffin. It's not a good start.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": -20, "stress": 20},
            "difficulty": "hard",
            "deadly": "Went to apologise to the vampires, at night, alone",
            "sets": {"rep": {"vampires": "+4"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "faction_vampire_night_bus",
                                "option": "help_him_find_his_stop",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You remind them about the night bus. There is a long pause, some muttering about timetables, and the shadow stops following you.",
                    "failure": "You bring up the night bus. It turns out that is one of the complaints.",
                },
            ],
        },
        {
            "label": "Hire a vampire hunter",
            "description": "A professional. With a crossbow.",
            "critical_success": "The hunter is brilliant. The shadow is gone, the vampires sign a truce, and the hunter leaves you a discount card.",
            "success": "The hunter scares them off for good. It costs a fortune, but you sleep at night again.",
            "mild_success": "The hunter mostly scares a neighbour's cat, but the shadow does keep its distance.",
            "mild_failure": "The hunter is a teenager with a water pistol full of holy water. It doesn't go well.",
            "failure": "The hunter turns out to be a vampire. A very good business model.",
            "critical_failure": "The hunter shoots your front door with a crossbow, sends you the bill and leaves.",
            "money_lost": {"critical_failure": -90},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Ask your bus pupil to put in a word",
            "description": "He owes you for the diagrams.",
            "critical_success": "He stands up in front of the whole castle with your diagram. The Count is moved, forgives everything and asks about the number 9.",
            "success": "He has a quiet word. The shadow stops following you and leaves a polite note.",
            "mild_success": "He has a word. They will stop, mostly, except on Tuesdays.",
            "mild_failure": "He misses the bus to the meeting.",
            "failure": "He argues your case using a timetable from 1958 and loses.",
            "critical_failure": "He gets muddled and tells them you sent him to the wrong stop on purpose.",
            "conditions": {
                "happened": [
                    {
                        "event": "faction_castle_thank_you",
                        "option": "give_him_a_proper_bus_lesson",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"vampires": "+3"}},
        },
    ],
}
