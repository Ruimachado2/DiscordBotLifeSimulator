# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_late_sander [diy/late_sander.py]: volunteer_on_the_desk on a win (in 3 to 9 days)
# --- End of story links ---

# The Tool Library

EVENT = {
    "id": "diy_tool_library",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Tool Library",
    "description": "The community tool library will lend you anything, provided you sign the big book. The woman on the desk says the last person to return a sander late is 'being dealt with'.",
    "options": [
        {
            "label": "Borrow the sander",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "diy_late_sander", "option": "ask_nicely", "outcome": "win"}
                        ]
                    },
                    "success": "You once went to get a sander from a late borrower, so you know what happens to them. A smooth job, back early.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "diy_neighbour_drill", "option": "lend_it", "outcome": "loss"}
                        ]
                    },
                    "success": "After what happened to your drill, you treat the sander like a newborn. Returned on time.",
                },
            ],
            "description": "Live dangerously.",
            "critical_success": "You sand everything in sight to a silken finish, return it early and are made Member of the Month.",
            "success": "A smooth job, returned on time.",
            "mild_success": "You get half a door done before it's due back.",
            "mild_failure": "You sand straight through a table top.",
            "failure": "It's late by a day, and there's a late charge.",
            "critical_failure": "The sander escapes across town without you and you're held responsible.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "money_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-M"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Volunteer on the desk",
            "description": "Power over sanders.",
            "critical_success": "You run it so well that they name a shelf after you, and give you a small payment.",
            "success": "A pleasant shift of stamping and advising.",
            "mild_success": "You mostly sort screws.",
            "mild_failure": "You lend the same ladder to two people.",
            "failure": "You lose the big book.",
            "critical_failure": "You're now the one dealing with the sander person. It's awful.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Back slowly out",
            "description": "Not worth it.",
            "critical_success": "On the way out you find a perfectly good toolbox marked FREE.",
            "success": "You leave with your record still clean.",
            "mild_success": "She makes you sign the book just for visiting.",
            "mild_failure": "You trip over a wheelbarrow.",
            "failure": "The door sticks and she asks if you're stealing it.",
            "critical_failure": "You're entered in the book under 'suspicious'.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
