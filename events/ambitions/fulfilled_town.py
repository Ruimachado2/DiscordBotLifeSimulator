# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_town_made [ambitions/after_ambition_town_made.py]: ask_for_a_zebra_crossing_instead on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The pride of the town: the price of it (fulfilled_town).

EVENT = {
    "id": "ambition_town_made",
    "weight": 3,
    "once": True,
    "conditions": {"flags": ["fulfilled_town"]},
    "title": "A Bench With Your Name",
    "description": "The council would like to honour the **pride of the town**. There is money for a bench, or for a small statue of somebody else with your face on. They need an answer by Tuesday.",
    "options": [
        {
            "label": "Have the bench",
            "description": "Somewhere to sit.",
            "critical_success": "The bench is warm in all weathers and nobody can explain it. People queue to thank you.",
            "success": "It's a good bench, and people bring you a cup of tea there every day.",
            "mild_success": "It's a short bench. Still yours.",
            "mild_failure": "Your name is spelt a bit wrong on the sign.",
            "failure": "It faces the bins. Everyone says how like you that is.",
            "critical_failure": "It's installed in the duck pond. There's a ceremony anyway.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask for a zebra crossing instead",
            "description": "Something useful.",
            "critical_success": "The crossing is so good that traffic stops for it from streets away. Mayor {mayor} weeps.",
            "success": "It's painted by Friday. Everyone who crosses says your name.",
            "mild_success": "It gets painted, in cream and brown.",
            "mild_failure": "It's painted on the wrong road, where nothing comes.",
            "failure": "The geese claim it, and now nothing crosses at all.",
            "critical_failure": "The paperwork makes you liable for it. Somebody slips, and their claim is enormous.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "standing": {
                "success": {"council": "+1", "neighbours": "+1"},
                "critical_success": {"council": "+2", "neighbours": "+2"},
            },
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": -160},
        },
        {
            "label": "Say you'd rather not",
            "description": "Modest.",
            "critical_success": "Your modesty is so admired that they give you a hamper and name the hamper after you.",
            "success": "They respect it, and you sleep well.",
            "mild_success": "They give you a certificate anyway.",
            "mild_failure": "They think you're waiting for a bigger statue.",
            "failure": "It's taken as an insult to the Parks Committee.",
            "critical_failure": "They erect the statue to spite you. It has your nose, only more so.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
