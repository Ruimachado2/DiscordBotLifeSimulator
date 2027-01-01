# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_front_step [geese/after_geese_front_step.py]: raise_a_point_of_order on a loss (in 2 to 8 days)
#   after_geese_front_step_well [geese/after_geese_front_step_well.py]: raise_a_point_of_order on a win (in 2 to 8 days)
# --- End of story links ---

# Home: the geese are holding a meeting on the doorstep.

EVENT = {
    "id": "geese_front_step",
    "title": "A Meeting on the Step",
    "description": "You open the front door to find a goose committee in session on the step. There's an agenda, a chairgoose with a tiny gavel and no way past.\n\nThey appear to be on item three of twenty.",
    "options": [
        {
            "label": "Bring out refreshments",
            "description": "Meetings run on biscuits.",
            "critical_success": "The committee votes you a Friend of the Assembly, unanimously, and finishes early in your honour.",
            "success": "Water and crackers go down very well. They shuffle aside to let you through.",
            "mild_success": "They accept, and add the biscuits to the agenda as item twenty-one.",
            "mild_failure": "You've brought the wrong biscuits. This is now item four.",
            "failure": "They settle in for the whole day, expecting lunch.",
            "critical_failure": "You serve pate sandwiches. The gavel falls silent. So does the street.",
            "conduct": "kind",
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-XS"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Raise a point of order",
            "description": "Speak their language: procedure.",
            "critical_success": "Your point is so sharp that they adjourn, carry you shoulder high and hold the next meeting somewhere else.",
            "success": "The chairgoose considers, agrees and moves the meeting two doors down.",
            "mild_success": "Your point is noted. They budge up a little.",
            "mild_failure": "You're ruled out of order and made to wait until any other business.",
            "failure": "You're co-opted as secretary and take minutes until dusk.",
            "critical_failure": "Your point is so badly put that they open an inquiry into you, on your own doorstep.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Shoo them off with a broom",
            "description": "It is your doorstep.",
            "critical_success": "One flourish and they withdraw in good order, leaving the agenda behind. It's fascinating.",
            "success": "They leave, grumbling, with their gavel.",
            "mild_success": "They move one step down and carry on.",
            "mild_failure": "They take the broom.",
            "failure": "The committee reconvenes as an army.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "Forty geese answer the chairgoose's honk. You're trapped indoors until teatime and the broom is never seen again.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": 20},
        },
        {
            "label": "Climb out of the window",
            "description": "Let them finish.",
            "critical_success": "Out you hop without a single goose noticing. You feel like a secret agent.",
            "success": "A neat exit. The meeting carries on without you.",
            "mild_success": "You get out, leaving a button on the latch.",
            "mild_failure": "A goose looks round just as you're half out. You chat like that for a while.",
            "failure": "You land in the recycling.",
            "critical_failure": "You land on the chairgoose's hat.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
