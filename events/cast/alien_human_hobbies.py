# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_alien_queue_demonstration [cast/alien_queue_demonstration.py]: teach_them_to_queue on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# Znarf has been told to take up a human hobby. Only before the street war.

EVENT = {
    "id": "cast_alien_human_hobbies",
    "title": "One Human Hobby, Please",
    "weight": 2,
    "conditions": {
        "cast": {"alien": "met"},
        "not_happened": [{"event": "war_arrival"}],
    },
    "description": "{alien} is back with a new form. 'Head office requires me to acquire one human hobby by teatime,' they say. 'I have the box. I do not know what goes in it.'",
    "options": [
        {
            "label": "Teach them to garden",
            "description": "Start with a bulb.",
            "critical_success": "The bulb comes up in ten minutes, taller than the fence and smelling of toffee. {alien} is overjoyed.",
            "success": "{alien} plants a neat row and pats each one with a different hand.",
            "mild_success": "{alien} enjoys the mud. The planting can wait.",
            "mild_failure": "{alien} plants the trowel and waters it faithfully.",
            "failure": "{alien} pulls up everything green, to see if it's all right.",
            "critical_failure": "The soil doesn't like them. Nor does the hose, and you both get soaked.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"alien": "+1"}},
            "failure_sets": {"cast": {"alien": "-1"}},
        },
        {
            "label": "Teach them to queue",
            "description": "The favourite thing to do round here.",
            "critical_success": "{alien} queues so beautifully that strangers join behind. Head office calls it the finest hobby ever filed.",
            "success": "{alien} is good at it at once, and tuts properly at someone who pushes in.",
            "mild_success": "{alien} queues well, though facing the wrong way.",
            "mild_failure": "{alien} starts a second queue for the same thing and there is muttering.",
            "failure": "{alien} goes straight to the front with a winning smile. You are blamed.",
            "critical_failure": "{alien} beams the whole queue up to tidy it. It takes all day to get them down.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"alien": "+1"}},
            "failure_sets": {"cast": {"alien": "-1"}},
        },
        {
            "label": "Teach them a card game",
            "conduct": "selfish",
            "description": "Three hands is surely cheating.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_alien_doorstep_study",
                                "outcome": "win",
                                "option": "offer_a_cup_of_tea",
                            },
                        ],
                    },
                    "success": "You play over tea, in a cup held in all three hands. {alien} writes 'snap' on the form in capitals.",
                },
            ],
            "critical_success": "{alien} lets you win with such skill that you never notice, and tucks a pot of coins into your pocket.",
            "success": "A lovely long game. {alien} writes 'snap' on the form in capitals.",
            "mild_success": "You play two rounds before the rules give out.",
            "mild_failure": "{alien} wants three written copies of the rules before starting.",
            "failure": "{alien} wins every hand and apologises after each one, which is worse.",
            "critical_failure": "You're caught peeking. {alien} is so disappointed that they file the deck as evidence.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "sets": {"cast": {"alien": "+2"}},
            "failure_sets": {"cast": {"alien": "-1"}},
        },
        {
            "label": "Tell them to try the library",
            "description": "Somebody else's job.",
            "critical_success": "{alien} finds a whole shelf on hobbies and sends you a card saying you changed their life.",
            "success": "{alien} thanks you and goes off with a list.",
            "mild_success": "{alien} goes, a bit unsure which way.",
            "mild_failure": "{alien} comes back to ask what a library is.",
            "failure": "{alien} had hoped to do it with you, and says so.",
            "critical_failure": "{alien} borrows a book in your name and it is now in orbit.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "failure_sets": {"cast": {"alien": "-1"}},
        },
        {
            "label": "Teach them to juggle",
            "description": "Three hands. What could be easier?",
            "conditions": {
                "experiences": [
                    "juggling",
                ],
            },
            "critical_success": "{alien} keeps eleven things up at once, unicycling. Head office sends a bonus to the teacher.",
            "success": "They're a natural. Three hands was what juggling had been waiting for.",
            "mild_success": "They manage two balls with three hands, thoughtfully.",
            "mild_failure": "The third hand keeps the ball as a sample.",
            "failure": "They juggle your crockery, most of the way.",
            "critical_failure": "They switch off gravity to help. You pay for everything that came down afterwards.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "alien": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "alien": "-1",
                },
            },
        },
    ],
}
