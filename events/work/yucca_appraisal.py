# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_plant_promoted [work/plant_promoted.py]: congratulate_your_new_boss on a win (in 5 to 12 days)
# --- End of story links ---

# The yucca that got promoted over you (work_plant_promoted) holds your appraisal.

EVENT = {
    "id": "work_yucca_appraisal",
    "title": "Your Work Review with the Yucca",
    "description": "The yucca has been your boss for a while now, and it's time for your yearly work review. You sit across from the pot in Meeting Room Two. There is a form. There is a long silence.\n\nHR says the yucca 'likes to let other people do the talking'.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": ["has_job"],
    },
    "once": True,
    "after": {
        "event": "work_plant_promoted",
        "option": "congratulate_your_new_boss",
        "outcome": "win",
        "in_days": [
            5,
            12,
        ],
    },
    "options": [
        {
            "label": "Water it before you begin",
            "description": "A small kindness, professionally.",
            "critical_success": "A new leaf opens in front of you. HR calls it the best work review ever recorded and doubles your bonus.",
            "success": "The yucca perks up. You're rated 'exceeds expectations'.",
            "mild_success": "The yucca looks pleased, or damp. You're rated 'meets'.",
            "mild_failure": "You overwater it, and it spends the meeting dripping at you.",
            "failure": "Water goes over the form. Your rating is now a blue smudge.",
            "critical_failure": "You water the boss's laptop. The yucca says nothing, which is devastating.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Ask for a raise",
            "description": "It can hardly say no.",
            "critical_success": "It doesn't say no for eleven whole minutes, which under company policy counts as a yes. A very large yes.",
            "success": "No objection is raised. HR processes the raise.",
            "mild_success": "A leaf droops slightly. HR reads it as half a yes.",
            "mild_failure": "A leaf falls on the form. HR reads it as a clear no.",
            "failure": "The yucca's silence goes on until the room is booked by someone else.",
            "critical_failure": "A spider comes out of the soil and HR says the talk is over.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "sets": {
                "income": "+2",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Fill the silence with honesty",
            "description": "Tell it everything.",
            "critical_success": "You talk for an hour about your hopes. You leave lighter, taller and, according to HR, 'ready for promotion'.",
            "success": "You feel properly heard. Nobody has listened that long in years.",
            "mild_success": "It's nice to say it out loud, though somebody was in the next room.",
            "mild_failure": "You admit to the stapler. That was not on the form.",
            "failure": "Halfway through you realise that someone is writing it all down.",
            "critical_failure": "You cry into the pot. The yucca puts you on a plan to improve.",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
