# The Tuesday Pie

EVENT = {
    "id": "school_mystery_meat",
    "stages": ["teen"],
    "title": "The Tuesday Pie",
    "description": (
        "The school canteen serves shepherd's pie every Tuesday. Today the "
        "pie moved. Not much. Just a gentle shuffle to the left, like it was "
        "getting comfortable.\n\n"
        "The dinner lady slaps a portion on your tray. 'Eat up,' she says. "
        "'It's had a long day.'"
    ),
    "options": [
        {
            "label": "Eat it anyway",
            "description": "You're hungry and it's only slightly alive.",
            "critical_success": "It's the best pie you've ever had. You feel strangely powerful and can now hear what the potatoes are thinking.",
            "success": "Delicious. A bit wriggly at the end, but delicious.",
            "mild_success": "It's fine. It hums the school song while you chew, which puts you off the pudding.",
            "mild_failure": "The pie fights back. You win, eventually, but you spend the afternoon in the nurse's office.",
            "failure": "The pie wins. You're off school for three days, and the pie gets a gold star.",
            "critical_failure": "The pie eats YOU, a bit. The canteen is closed for an investigation and the gravy refuses to comment.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Eaten by the Tuesday shepherd's pie",
        },
        {
            "label": "Adopt the pie",
            "conduct": "kind",
            "description": "It looks lonely. Give it a name.",
            "critical_success": "You name it Kevin. Kevin becomes the school mascot and you get a free lunch every day as his official keeper. At the end of term Kevin comes home with you.",
            "success": "The pie follows you around like a small, steaming dog. People think you're cool.",
            "mild_success": "The pie likes you, but it also likes the radiator, and you lose it after double maths.",
            "mild_failure": "The pie goes cold in your bag overnight. You're not sure if it's sulking or dead.",
            "failure": "The pie gets into the chemistry lab and fuses with a beaker. The fire brigade are involved.",
            "critical_failure": "The pie gets the other leftovers to join together. The custard refuses to work and they're all blaming you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Report it to the head teacher",
            "description": "Somebody in charge should know the pie is mobile.",
            "critical_success": "The council sends inspectors, the canteen gets a refit, and they name the new salad bar after you.",
            "success": "The pie is quietly removed. Chips are served instead. You are a hero.",
            "mild_success": "The head teacher thanks you, then serves the pie at the staff meeting. Nobody mentions it again.",
            "mild_failure": "The head teacher says the pie 'has as much right to be here as anyone'. You get a leaflet about being kind to others.",
            "failure": "The dinner ladies find out who told. Your portions are tiny for the rest of term.",
            "critical_failure": "The head teacher IS the pie. You've been reporting the pie to the pie all along.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Bring a packed lunch from now on",
            "description": "Cheese sandwiches don't move.",
            "critical_success": "Your mum's sandwiches are so good that a queue forms at your table. You run a small sandwich empire by Friday.",
            "success": "Cheese sandwich, apple, crisps. Nothing moves. Peace.",
            "mild_success": "The sandwich is fine, though the pie stares at you across the canteen all week.",
            "mild_failure": "Your packed lunch gets squashed in your bag every single day. You eat a flat sandwich in silence.",
            "failure": "A seagull steals your sandwich every day at 12:15 exactly. It has a schedule.",
            "critical_failure": "The pie, offended, climbs into your lunchbox overnight. You find it nestled next to your yoghurt, smiling.",
            "checks": {"stress": -1},
            "effects": {"health": "+XS", "money": "-XS", "stress": "-S"},
        },
    ],
}
