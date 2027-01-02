# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_hair_hood_dryer [hairdressers/after_hair_hood_dryer.py]: duck_out_early on a win (in 2 to 8 days)
# --- End of story links ---

# Under the Big Dryer

EVENT = {
    "id": "hair_hood_dryer",
    "stages": ["adult", "senior"],
    "title": "Under the Big Dryer",
    "description": "You're under one of those great big round hair dryers. It hums, then begins to hum in a way that sounds like a radio station from somewhere else.",
    "options": [
        {
            "label": "Listen closely",
            "description": "Tune your head.",
            "critical_success": "You catch next week's weather and an excellent soup recipe. You feel ever so clever.",
            "success": "It's a calm voice reading out names of roundabouts. Oddly soothing.",
            "mild_success": "Mostly static, with one very good tune you can't get out of your head.",
            "mild_failure": "The voice says your name, then 'no, not that one'.",
            "failure": "You come out answering questions nobody asked.",
            "critical_failure": "Your hair stands straight up and hums the weather news for ships until bedtime.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Have a chat with it",
            "description": "It's an appliance. Be polite.",
            "critical_success": "The dryer has been lonely for years. It gives you the softest, bounciest hair in history.",
            "success": "It purrs and turns down to a lovely warm setting.",
            "mild_success": "It's pleasant, but talks mainly about fluff.",
            "mild_failure": "You say 'blowing hot air' and it takes this personally.",
            "failure": "It clamps down and won't let you up until you apologise.",
            "critical_failure": "It tells every appliance it knows. Your kettle won't look at you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "sets": {
                "rep": {
                    "appliances": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                }
            },
            "critical_failure_sets": {
                "rep": {
                    "appliances": "-2",
                }
            },
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Leave early",
            "key": "duck_out_early",
            "description": "Damp is fine.",
            "critical_success": "Your half-dry hair settles into perfect waves. The stylist asks how you did it.",
            "success": "You slide out unharmed and slightly moist.",
            "mild_success": "You slide out, leaving one roller behind forever.",
            "mild_failure": "You go home damp on a cold day.",
            "failure": "You stand up too soon and wear the dryer like a diving helmet.",
            "critical_failure": "You take the dryer's lid with you, and it's apparently an antique.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Pass on the toaster's regards",
            "description": "Appliances like to hear news.",
            "critical_success": "The dryer is overjoyed. It gives you a blow-dry usually reserved for royalty.",
            "success": "It hums happily and dries you to perfection.",
            "mild_success": "It says the toaster owes it a letter, but it's pleased.",
            "mild_failure": "There was some history there. It runs a bit hot.",
            "failure": "It thinks the toaster thinks it's very important these days, and takes it out on you.",
            "critical_failure": "The two of them have not spoken since a fuse blew in 1998. It was the toaster's fault.",
            "conditions": {"flags": ["pet_toaster"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
            "sets": {"rep": {"appliances": "+1"}},
        },
    ],
}
