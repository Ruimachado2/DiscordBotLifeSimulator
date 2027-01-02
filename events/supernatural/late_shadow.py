# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_late_shadow [supernatural/after_super_late_shadow.py]: ask_it_politely_to_be_on_time on a loss (in 2 to 8 days)
#   after_super_late_shadow_well [supernatural/after_super_late_shadow_well.py]: ask_it_politely_to_be_on_time on a win (in 2 to 8 days)
# --- End of story links ---

# The Shadow That Arrives Late

EVENT = {
    "id": "super_late_shadow",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Shadow That Arrives Late",
    "description": (
        "Your shadow has started turning up about five minutes after you do. "
        "You walk into the kitchen, and it slides in a little while later, "
        "looking vaguely apologetic.\n\n"
        "It doesn't seem to mean anything by it. It just seems to be busy."
    ),
    "options": [
        {
            "label": "Wait for it",
            "description": "It's only five minutes. Put the kettle on.",
            "critical_success": "You wait, the shadow arrives, and the two of you have a very pleasant pot of tea. You feel more whole than you have in years.",
            "success": "It slips in, you nod, and the day carries on as though nothing happened.",
            "mild_success": "It arrives a little out of breath. You feel a bit sorry for it.",
            "mild_failure": "You wait so long that the tea goes cold and you feel faintly silly.",
            "failure": "It turns up in the wrong room and has to be fetched, politely.",
            "critical_failure": "It arrives, looks at you for a moment, and then leaves again. You are left in an oddly small silhouette.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "super_reflection_strike"}]},
                    "success": "It slips in, holding a very small sign about fair pay. You put the kettle on. You've been here before.",
                    "failure": "It doesn't come. Your reflection has been talking to it.",
                }
            ],
        },
        {
            "label": "Walk very slowly",
            "description": "Let it keep up.",
            "critical_success": "You glide along at a pleasant dawdle, and for the first time you notice the little things. Your shadow is delighted.",
            "success": "A slow, shared stroll. Neither of you rushes, and neither of you minds.",
            "mild_success": "You get most of the way there. People walk past you on both sides and look annoyed.",
            "mild_failure": "You are late for the bus, but your shadow isn't, which seems unfair.",
            "failure": "You are so slow that you are late for three things. The shadow was early for all of them.",
            "critical_failure": "You walk so slowly that your shadow overtakes you. It is not sure what to do next.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+XS", "fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask it politely to be on time",
            "description": "A firm but friendly word.",
            "critical_success": "It nods, straightens up and is on time for a full month. It even starts to arrive early, just to be nice.",
            "success": "It takes the hint and stays closer. It feels like you have real company.",
            "mild_success": "It shortens to four minutes late. It's a start.",
            "mild_failure": "It doesn't answer, but does the little shrug that shadows do.",
            "failure": "It takes offence and goes the other way for the rest of the afternoon.",
            "critical_failure": "It sulks. You spend the evening under a lamp, trying to find a fair angle.",
            "checks": {"social": 1},
            "effects": {"social": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stand in the dark to be safe",
            "description": "No light, no shadow, no problem.",
            "critical_success": "In the gloom you are entirely at peace. Nobody, not even you, can say where you end.",
            "success": "A good, quiet evening. The shadow is quite relieved.",
            "mild_success": "You trip over a chair, apologise to it and feel more relaxed afterwards.",
            "mild_failure": "You stub your toe on a table you were sure had been moved.",
            "failure": "You sit in the dark so long that the neighbours think you've gone away.",
            "critical_failure": "You switch on the light and your shadow's chair is empty. It says it'll be back soon.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"health": "-XS", "happiness": "-S"},
        },
        {
            "label": "Ask your reflection to fetch it",
            "description": "You supported it during its strike.",
            "critical_success": "Your reflection marches in, pulling your shadow by the ear. Both are early from now on, and you feel wonderfully whole.",
            "success": "One word from your reflection and the shadow is on time again. They stick together.",
            "mild_success": "It catches up, sulking.",
            "mild_failure": "Your reflection says it'll ask around.",
            "failure": "They go off together for the afternoon.",
            "critical_failure": "The two of them start their own union, and you are the boss they are against.",
            "conditions": {
                "happened": [
                    {
                        "event": "super_reflection_strike",
                        "option": "join_the_strike",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
