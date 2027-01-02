# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_kebab_oracle [food_disasters/after_food_kebab_oracle.py]: ask_for_no_sauce on a loss (in 2 to 8 days)
#   after_food_kebab_oracle_well [food_disasters/after_food_kebab_oracle_well.py]: ask_for_no_sauce on a win (in 2 to 8 days)
# --- End of story links ---

# The Kebab Van Oracle

EVENT = {
    "id": "food_kebab_oracle",
    "title": "The Kebab Van Oracle",
    "description": (
        "It's 3am after a night out, and there's a kebab van you've never "
        "seen before parked in the fog. The man inside has no name badge, "
        "only a sign: 'SAUCE REVEALS ALL'.\n\n"
        "He says each sauce shows you a different future. The garlic one "
        "is bubbling ominously."
    ),
    "stages": ["young_adult"],
    "options": [
        {
            "label": "Garlic sauce",
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "mild_success": "The sauce swirls into {ex} eating chips alone. You feel better than you should.",
                    "failure": "The sauce swirls into {ex}, looking extremely well. You eat the kebab anyway, bitterly.",
                }
            ],
            "description": "The classic. The prophecy of the people.",
            "critical_success": "The garlic sauce shows you exactly what to do with your life. You wake up with a plan, a spring in your step and very strong breath.",
            "success": "The sauce swirls into a picture of you, happy and successful. You feel oddly confident for days.",
            "mild_success": "The prophecy is a bit blurry, but it definitely included a good job. Or a good dog. One of the two.",
            "mild_failure": "The garlic shows you a future where nobody sits near you on the bus. That turns out to be next week.",
            "failure": "The sauce shows you a vision of yourself eating this kebab, regretting it. Accurate.",
            "critical_failure": "The garlic is so strong you lose your sense of smell for a month. You also lose two friends.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
        },
        {
            "label": "Chilli sauce",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "food_chilli_contest",
                                "option": "eat_all_twelve_wings",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After twelve volcano wings this is as mild as ketchup. The vision is clear, brave and obviously about you.",
                    "failure": "Even a volcano wing champion has a limit. You lie on the pavement, steaming gently, as the van drives off.",
                }
            ],
            "description": "Extra hot. For the bold of destiny.",
            "critical_success": "Through the tears, you see a blazing future of adventure and glory. You also see God. He says hi.",
            "success": "A vision of courage and success. Your mouth is on fire but your soul is ready.",
            "mild_success": "You see something exciting, but mostly through tears. Still, it felt important.",
            "mild_failure": "The chilli melts your vision and most of your tongue. You can taste colours now.",
            "failure": "You spend the night lying on the pavement, steaming gently, while the van drives off.",
            "critical_failure": "The chilli is too strong for mortal mouths. Paramedics find you smouldering under a streetlight.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Saw the future in the chilli sauce and it was very short",
        },
        {
            "label": "Ask for no sauce",
            "description": "Some futures are better left unknown.",
            "critical_success": "The man nods with deep respect, gives you a free kebab and says 'the unwritten path is the strongest'. You feel incredible.",
            "success": "A plain kebab and no visions. It's surprisingly peaceful. You sleep like a baby.",
            "mild_success": "A dry kebab, but a quiet mind. Fair trade.",
            "mild_failure": "The man looks deeply disappointed in you. You feel it for days.",
            "failure": "Without sauce, the kebab is so dry you spend the walk home coughing. The van has vanished.",
            "critical_failure": "The man curses you for refusing the sauce. Every sandwich you eat from now on is slightly too dry.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Ask for the job",
            "description": "Become the next oracle.",
            "critical_success": "He hands you the apron and vanishes into the fog. You now run the van and see everyone's future. Tips are excellent.",
            "success": "He gives you a weekend shift. The pay's decent and you learn three secrets of the universe.",
            "mild_success": "A trial shift that somehow turns into a regular one. You only see the future of two customers, and one of them was a pigeon.",
            "mild_failure": "You burn yourself on the grill and accidentally prophesy the winner of a dog show.",
            "failure": "He makes you wash up all night, then disappears without paying you.",
            "critical_failure": "He gives you the job, then you realise you're stuck in the van until someone else asks. Nobody asks for weeks.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "intelligence": "+S", "stress": "+S"},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "critical_failure_sets": {"flags": ["has_job"], "income": "+2"},
        },
        {
            "label": "Ask it about your future with {partner}",
            "description": "Two portions of prophecy.",
            "conditions": {"partner": ["dating", "married"]},
            "critical_success": "The sauce shows the two of you, very old, sharing chips and still arguing about vinegar. You ring {partner} at half past three to say so, and get a very sleepy 'I love you too'.",
            "success": "A warm swirl shows {partner} laughing. You save them a kebab and they are touched.",
            "mild_success": "It shows {partner} asleep, which is accurate. You feel fond all the way home.",
            "mild_failure": "It shows {partner} asking where you've been. Also accurate.",
            "failure": "The sauce shows an argument about the washing up, in enormous detail.",
            "critical_failure": "The sauce shows {partner} finding garlic sauce on the pillow. It comes true by morning.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
