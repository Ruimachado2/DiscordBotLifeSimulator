# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_sofa_bus [home_life/sofa_bus.py]: help_her_get_it_on_the_bus on a win (in 3 to 9 days)
# --- End of story links ---

# Follows putting the pavement sofa on the bus.

EVENT = {
    "id": "home_sofa_terminus",
    "stages": ["young_adult", "adult", "senior"],
    "title": "End of the Line",
    "description": "A bus ticket has come through your door with writing on the back. The woman and the sofa have reached the depot. 'He says it can't stay on board,' she writes. 'It's ever so comfy. Will you come?'",
    "after": {
        "event": "home_sofa_bus",
        "option": "help_her_get_it_on_the_bus",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Go and fetch it",
            "description": "It's still your sofa. Probably.",
            "critical_success": "Down the back cushion are all the fares it collected on the way. It was a very busy sofa.",
            "success": "You get it home on two buses and a great deal of goodwill.",
            "mild_success": "It comes home smelling of depot.",
            "mild_failure": "The drivers won't let you have it until they've finished their tea.",
            "failure": "You carry the wrong sofa half a mile.",
            "critical_failure": "You lift it, something in your back lets go, and you both stay at the depot till dark.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Let the drivers keep it",
            "description": "They've had long shifts.",
            "critical_success": "They name it in your honour and give you a pass for the whole of the number twelve route.",
            "success": "It is installed in the canteen. There is already a queue.",
            "mild_success": "They take it, apart from one cushion, which they post back.",
            "mild_failure": "The inspector wants a form about it.",
            "failure": "The drivers argue over whose turn it is.",
            "critical_failure": "Buses stop running while the whole depot has a sit, and everyone is told it's your fault.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tear up the ticket",
            "description": "What sofa?",
            "critical_success": "The sofa finds a lovely home on its own and sends no further word.",
            "success": "You hear nothing more, and sleep well.",
            "mild_success": "A second ticket arrives, just saying 'Oh.'",
            "mild_failure": "The driver waves at you from every bus for a week.",
            "failure": "The bus stops outside and hoots. On purpose.",
            "critical_failure": "The woman tells the whole route what you did.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
