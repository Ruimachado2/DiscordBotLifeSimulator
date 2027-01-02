# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_exchange_student [alien_abduction/exchange_student.py]: show_glorp_around_school on a win (in 14 days)
# --- End of story links ---

# Follows "Show Glorp around school" in exchange_student.py.

EVENT = {
    "id": "alien_glorp_returns",
    "title": "Glorp Presses the Button",
    "description": (
        "The little device Glorp left you has been under your bed ever since the school exchange. Tonight it starts to hum. By the time you've found your slippers, it has shone a polite, glowing message onto the ceiling:\n\n'Hello old friend. Visiting Earth. Please have tea ready. Bring a hat.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Put the kettle on",
            "description": "Glorp always liked tea. Mostly the cup.",
            "critical_success": "Glorp arrives with a cake the size of a moon, the tea is perfect, and you two talk until sunrise. You're still best friends across the stars.",
            "success": "Glorp arrives, eats the cup and four biscuits, and you catch up on everything you've both missed in an hour.",
            "mild_success": "It's nice to see Glorp, but they eat the teapot, then apologise in a deep, sad voice.",
            "mild_failure": "You forget the hat. Glorp is hurt for a whole minute, then forgives you and eats it.",
            "failure": "Glorp has forgotten your name, then remembered it as 'Specimen' and used that all evening.",
            "critical_failure": "Glorp arrives early, in a ship the size of a house, and parks it on the neighbour's greenhouse. The tomatoes are gone, the street is awake and the whole road knows whose friend it is.",
            "critical_failure_sets": {"rep": {"neighbours": "-3"}},
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Glorp"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Glorp arrives with a cake the size of a moon, the tea is perfect, and you two talk until sunrise. Some friendships are good across any number of stars.",
                },
                {
                    "conditions": {"flags": ["abducted"]},
                    "success": "Glorp arrives, eats the cup and four biscuits, and asks if you were the one in the empty road with all the lights. 'My uncle,' says Glorp. 'He says sorry.'",
                    "mild_success": "It's nice to see Glorp, but they eat the teapot, then apologise on behalf of the lights on that road.",
                },
            ],
            "checks": {"social": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Ask Glorp for a favour",
            "description": "You did show them round the whole school. Glorp might know somebody.",
            "critical_success": "Glorp knows someone who fixes ships, someone who cancels taxes and someone who sells shoes for very strange feet. By the morning you've got a gift from each.",
            "success": "Glorp asks the right people for you and a mysterious cheque appears the next day, signed with a little drawing of a squid.",
            "mild_success": "Glorp's idea of a favour is a promise of a favour. You get the second part later.",
            "mild_failure": "The favour needs six forms signed in blood. It's blood from a species you've never met.",
            "failure": "Glorp misunderstands and donates a month's worth of your savings to a charity on Mars.",
            "critical_failure": "Glorp grants your wish. It's the first wish you made when you were nine, and it's embarrassing.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Go with Glorp for a quick lap of the Moon",
            "description": "Twenty minutes. You'll be back before the tea goes cold.",
            "critical_success": "You fly round the Moon twice, wave at the Earth and get a Moon-shaped souvenir spoon. It's the best night of your life.",
            "success": "A glorious lap of the Moon, a very short chat with a space whale and home before the kettle clicks.",
            "mild_success": "You have a nice time, though the Moon is smaller and colder than you remembered from school.",
            "mild_failure": "The lap takes three days. Anyone who was expecting you at work is not amused.",
            "failure": "You're sick into Glorp's lap from the spinning. It's the most Earth thing that's happened there in years.",
            "critical_failure": "Glorp's ship hits the Moon roundabout going the wrong way. You get a ticket and a dent.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "The lap takes three days. Anyone who was expecting you is not amused.",
                },
                {
                    "conditions": {"experiences": ["saucer_pilot"]},
                    "critical_success": "Glorp hands you the controls. You do the Moon roundabout perfectly, twice, and they give you a Moon-shaped souvenir spoon for it.",
                    "success": "Glorp lets you drive. You signal at the roundabout, wave at your old instructor and are home before the kettle clicks.",
                    "mild_success": "Glorp lets you drive until you stall it behind the Moon. It's still a nice evening.",
                    "critical_failure": "Glorp lets you drive. You take the Moon roundabout the wrong way, exactly as your instructor warned you. You get a ticket and a dent.",
                },
            ],
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"happiness": "+XL", "intelligence": "+S"},
            "failure_effects": {"health": -25, "job_performance": "-M"},
            "deadly": "Went for a quick lap of the Moon with an old school friend",
        },
        {
            "label": "Pretend you're out",
            "conduct": "shifty",
            "description": "It's late. You've got an early start.",
            "critical_success": "Glorp sees the dark window, leaves a thank-you note and a tiny glowing plant, and goes home happy. You sleep wonderfully.",
            "success": "Glorp knocks politely and leaves. In the morning there's a small, warm, mildly guilty note on the mat.",
            "mild_success": "Glorp waits for an hour, then writes 'sorry we missed you' and leaves a tiny parcel with the neighbour.",
            "mild_failure": "Glorp can see you through the wall. It waits until you give up.",
            "failure": "Glorp turns the whole house transparent, to be sure. You and your pyjamas are on show.",
            "critical_failure": "Glorp takes the hint, then the door, then the doorframe. 'Never mind,' says Glorp.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
