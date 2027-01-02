# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_vacuum_next_door [gadgets/vacuum_next_door.py]: let_it_expand on a big win (in 3 to 9 days)
# May book:
#   tech_vacuum_terms [gadgets/vacuum_terms.py]: start_a_little_business on a win (in 5 to 14 days)
# --- End of story links ---

# Follows letting the robot vacuum do next door.

EVENT = {
    "id": "tech_vacuum_waiting_list",
    "stages": ["adult", "senior"],
    "after": {
        "event": "tech_vacuum_next_door",
        "option": "let_it_expand",
        "outcome": "big_win",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "The Waiting List",
    "description": "Word has got round about the robot vacuum's trip next door. There are nine names on a list by your gate, and it's reading them.",
    "options": [
        {
            "label": "Start a little business",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_milk_every_morning",
                                "option": "run_a_milk_round",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your old milk customers sign up first. A steady round and a heavier purse.",
                    "mild_failure": "Number four thought you were bringing milk, and you've double-booked them.",
                }
            ],
            "description": "You keep the diary.",
            "critical_success": "Nine houses pay up front and two add a tip.",
            "success": "A steady round and a heavier purse.",
            "mild_success": "It will only do the houses with nice rugs.",
            "mild_failure": "You double-book number four.",
            "failure": "It tells each house about the others.",
            "critical_failure": "It takes a vase off number seven's shelf, somehow, and you pay.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let it choose",
            "description": "It's the talent.",
            "critical_success": "It picks the loneliest house first, and the whole road says how kind you are.",
            "success": "It does three and is very fulfilled.",
            "mild_success": "It does one, twice.",
            "mild_failure": "It chooses nobody and they blame you.",
            "failure": "It chooses the one neighbour you were avoiding, and you have to go.",
            "critical_failure": "It goes on strike for better bags.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Take the list down",
            "description": "It's just a home appliance.",
            "critical_success": "Everyone understands, and one sends a cake for your peace.",
            "success": "The fuss dies down by Friday.",
            "mild_success": "A few still knock.",
            "mild_failure": "It puts the list back up.",
            "failure": "It sulks under the sofa and blows dust at you.",
            "critical_failure": "Nine neighbours and one vacuum are now not speaking to you.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Let Crumbles take the bookings",
            "description": "It has a good head for orders.",
            "critical_success": "Crumbles books all nine with a deposit and a slice each.",
            "success": "A tidy diary, smelling faintly of toast.",
            "mild_success": "It only takes bookings at breakfast.",
            "mild_failure": "It quizzes every caller about their bread.",
            "failure": "Crumbles and the vacuum fall out over who's in charge.",
            "critical_failure": "Crumbs everywhere, on purpose, and a refund for number seven.",
            "conditions": {"flags": ["pet_toaster"], "pets": {"min": 1}},
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
