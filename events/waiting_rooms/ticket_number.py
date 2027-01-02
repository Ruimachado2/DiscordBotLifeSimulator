# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_suggestion_box [waiting_rooms/suggestion_box.py]: wait_it_out on a loss (in 3 days)
# --- End of story links ---

# Now Serving Number Four

EVENT = {
    "id": "wait_ticket_number",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Now Serving Number Four",
    "description": "You pull a ticket at the council office. It says 862. The board says 4, and it does not look like it will change soon.",
    "options": [
        {
            "label": "Wait it out",
            "description": "You've got all day. Apparently.",
            "critical_success": "The board leaps from 5 to 862. It has never done this before, and the staff applaud you.",
            "success": "You settle in, finish a crossword and get seen before closing.",
            "mild_success": "You're seen, but only about half your question.",
            "mild_failure": "The board reaches 861 and goes to lunch.",
            "failure": "You miss your number while looking at a stain on the ceiling.",
            "critical_failure": "The board resets to 1. A man beside you starts to hum.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "rep": {
                    "council": "+1",
                }
            },
        },
        {
            "label": "Swap tickets",
            "description": "Someone here has a low one.",
            "critical_success": "A kindly woman gives you number 5 and a boiled sweet. You're home before the kettle cools.",
            "success": "You trade a good story for a much better number.",
            "mild_success": "You get number 600. It's something.",
            "mild_failure": "You trade for a ticket that turns out to be from a different building.",
            "failure": "You're caught haggling and the whole room tuts at the same time.",
            "critical_failure": "The clerk confiscates both tickets and gives you one with a letter in it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_window_shut",
                                "option": "lie_on_the_floor_in_protest",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "Somebody recognises you as the one who got mopped over, and nobody will trade.",
                },
            ],
        },
        {
            "label": "Go home",
            "description": "It can wait.",
            "critical_success": "On the way out you meet the one clerk who knows the answer, on her break. Done in two minutes.",
            "success": "You leave with your afternoon intact.",
            "mild_success": "You leave, and keep the ticket just in case.",
            "mild_failure": "The same letter arrives again, in red.",
            "failure": "You miss a deadline you didn't know existed.",
            "critical_failure": "The council writes down that you ran away and charges you for the wasted ticket.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "failure_sets": {
                "rep": {
                    "council": "-1",
                }
            },
        },
        {
            "label": "Sit in your own chair",
            "description": "Your suggestion put it there.",
            "critical_success": "You're so comfortable that a clerk assumes you're staff, stamps your form and sends you home.",
            "success": "You wait in comfort, and other people thank you for the seating.",
            "mild_success": "It's comfy, though a man keeps asking for a go.",
            "mild_failure": "It wobbles. You did ask for more chairs, not good ones.",
            "failure": "Someone's already in it and won't hear about your suggestion.",
            "critical_failure": "You tell everyone it's your chair and are asked to prove that you own it.",
            "conditions": {
                "happened": [
                    {
                        "event": "wait_suggestion_box",
                        "option": "suggest_more_chairs",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "difficulty": "easy",
        },
    ],
}
