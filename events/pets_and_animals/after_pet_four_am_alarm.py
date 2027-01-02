# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_four_am_alarm [pets_and_animals/four_am_alarm.py]: shut_the_bedroom_door on a win (in 2 to 8 days)
# --- End of story links ---

# Follows pet_four_am_alarm, when "shut_the_bedroom_door" went well.

EVENT = {
    "id": "after_pet_four_am_alarm",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_four_am_alarm",
        "option": "shut_the_bedroom_door",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"pets": {"min": 1}},
    "title": "3:59",
    "description": "Shutting the bedroom door bought you some precious sleep. Your body hasn't got the message. At **3:59 sharp** you're wide awake, with nothing to do and nobody shouting.",
    "options": [
        {
            "label": "Get up and use it",
            "description": "The secret hour",
            "critical_success": "You bake, you stretch, you finish a jigsaw. You've never felt so ahead of life.",
            "success": "A peaceful hour and a good cup of tea.",
            "mild_success": "You get one sock sorted.",
            "mild_failure": "You stare into the fridge until five.",
            "failure": "You start a big job and leave it half done all over the floor.",
            "critical_failure": "You try quiet hoovering. There's no such thing.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Force yourself back to sleep",
            "description": "Eyes shut, count sheep",
            "critical_success": "You drift off and sleep till nine. Your body clock is cured.",
            "success": "Back to sleep within minutes.",
            "mild_success": "You doze, with one ear open.",
            "mild_failure": "The sheep shout for breakfast.",
            "failure": "You lie there until six, furious.",
            "critical_failure": "You drop off at last just as the bin lorry arrives, and sleep through the whole afternoon instead.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"health": 1},
        },
        {
            "label": "Go out for a dawn stroll",
            "description": "See who else is up",
            "critical_success": "You meet the baker, who gives you the first hot loaf and finds you some early work with good pay.",
            "success": "Fresh air and a pink sky.",
            "mild_success": "Nice, but a bit cold.",
            "mild_failure": "Nobody's up but a fox who doesn't like you.",
            "failure": "You've still got your slippers on.",
            "critical_failure": "A goose is up too, and doesn't care to be disturbed.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
    ],
}
