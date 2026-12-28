# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   vamp_speed_dating [vampire/speed_dating.py]: flirt_with_the_hunters_anyway on a win (in 3 to 8 days)
# May book:
#   vamp_morwenna_toothbrush [vampire/morwenna_toothbrush.py]: cook_her_dinner_at_yours, take_her_on_a_night_flight on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# Days after speed dating: Morwenna the hunter wants a second date.

EVENT = {
    "id": "vamp_morwenna_calls",
    "forms": ["vampire"],
    "conditions": {"partner": "single"},
    "once": True,
    "after": {
        "event": "vamp_speed_dating",
        "option": "flirt_with_the_hunters_anyway",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "title": "A Second Date with Morwenna",
    "description": "Morwenna from speed dating has posted you a note: 'Had a lovely three minutes. Dinner Friday? I'll leave the stake in the car.' There is a little drawing of the car.",
    "options": [
        {
            "label": "Cook her dinner at yours",
            "description": "No garlic. You checked twice.",
            "critical_success": "She stays until just before dawn and resigns from the Guild by text. She keeps the crossbow for spiders.",
            "success": "A charming evening. She only sizes up your heart once, and fondly.",
            "mild_success": "Dinner goes well, apart from the moment she measures the coffin.",
            "mild_failure": "She brought her own garlic bread. You spend dinner at the far end of the hall.",
            "failure": "The stake was not in the car.",
            "critical_failure": "The whole Guild was in the car. It was a very large car.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Take her on a night flight",
            "description": "Well, you fly. She cycles underneath.",
            "critical_success": "She says nobody has ever flapped at her so romantically. She tears up your file under the moon.",
            "success": "A lovely night ride. You swap hobbies, carefully.",
            "mild_success": "You flap into one lamp post. She finds it sweet.",
            "mild_failure": "She loses you over the allotments and goes home.",
            "failure": "She has a butterfly net. It is bat-sized.",
            "critical_failure": "You flap into her bicycle basket and she shuts the lid.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Send a polite note saying no",
            "description": "It's not you, it's the stakes.",
            "critical_success": "She writes back that it's the most considerate rejection a hunter has ever had, and takes your street off the round.",
            "success": "She sends a sad little face and no crossbow bolts.",
            "mild_success": "She takes it quite well, for someone standing outside.",
            "mild_failure": "She asks for a reason, in person, with a clipboard.",
            "failure": "Your note is read out at the Guild meeting.",
            "critical_failure": "The reply arrives through the window, attached to a bolt.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Turn up as your own cousin",
            "description": "A moustache should do it.",
            "critical_success": "She pretends to believe in the cousin for the whole evening, which is the kindest thing anyone's done for you since you grew fangs.",
            "success": "The cousin is a great success. She gives him her number.",
            "mild_success": "The moustache slips. She politely sticks it back on.",
            "mild_failure": "She asks the cousin to help stake you. You agree, awkwardly.",
            "failure": "You have no reflection. Neither has the cousin. She notices.",
            "critical_failure": "She stakes the moustache.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
