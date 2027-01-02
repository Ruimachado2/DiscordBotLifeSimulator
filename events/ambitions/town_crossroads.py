# Halfway to being the pride of the town: whose side are they on? Booked by engine/ambitions.py.

EVENT = {
    "id": "ambition_town_crossroads",
    "followup_only": True,
    "conditions": {"flags": ["ambition_town"]},
    "title": "The Matter of the Pond",
    "description": (
        "The council wants to drain the duck pond for a second car park. The street wants the "
        "pond. The frogs, who have sent a representative, would like it noted that they live in "
        "it.\n\n"
        "The village hall is full, the microphone is squeaking, and everybody has turned round to "
        "see what you say. **Whatever you pick will stick, however the dice fall.**"
    ),
    "options": [
        {
            "label": "Speak for the pond",
            "description": "With the street and the frogs, against the council.",
            "critical_success": "You speak for four minutes without notes. The pond is saved, the ducks are given a small plaque, and the council's representative leaves by the back.",
            "success": "The pond stays. You're carried round it, once, by people who then have to put you down for a rest.",
            "mild_success": "The pond stays, with one parking space in the middle. The street calls it a win. The council worries that everyone will want this now.",
            "mild_failure": "The council postpones the decision until everyone's gone home. The street and the frogs remember who stood up.",
            "failure": "The microphone dies halfway through. You finish in mime. The council isn't amused, but the street and the frogs are moved.",
            "critical_failure": "You fall in the pond while pointing at it. It's a powerful image, and the council uses it in a leaflet about safety. The frogs think it was a gesture of respect.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"rep": {"neighbours": "+2", "frogs": "+2", "council": "-3"}},
        },
        {
            "label": "Back the council",
            "description": "It is, technically, very good for parking.",
            "critical_success": "You make parking sound like poetry. Mayor {mayor} shakes your hand for the cameras. Behind him, forty frogs are packing.",
            "success": "The plan goes through. The council gives you a lanyard. Nobody else gives you anything.",
            "mild_success": "The plan goes through on a second count. The council owes you one. The street has gone very quiet.",
            "mild_failure": "The vote's too close to call, but everybody saw your hand go up.",
            "failure": "The plan falls through, and you're left standing beside it. The council appreciates the thought.",
            "critical_failure": "You're asked to pull the plug out, for the photograph. There is no plug. The council thanks you for looking. A frog writes your name down.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {"rep": {"council": "+3", "neighbours": "-2", "frogs": "-2"}},
        },
        {
            "label": "Suggest a floating car park",
            "description": "Everybody gets something. Nobody has ever done one.",
            "critical_success": "It works. Engineers come from abroad to look at it. The ducks charge by the hour, and all sides claim it was their idea.",
            "success": "Against all sense, it floats. Everyone agrees it's ugly, and everyone agrees to it.",
            "mild_success": "It floats until the second car. It's now a popular diving platform, and nobody's cross.",
            "mild_failure": "They set up a working group, and put you in it. It meets on Thursdays for the rest of time.",
            "failure": "The hall laughs. Then somebody asks for the drawings, and you don't have any drawings.",
            "critical_failure": "They let you try it with a small van. It wasn't your van. The hall is now united, at least, against you.",
            "critical_failure_effects": {"social": -25},
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"rep": {"council": "+2", "neighbours": "+2", "frogs": "+1"}},
            "critical_failure_sets": {"rep": {"council": "-1", "neighbours": "-1"}},
        },
    ],
}
