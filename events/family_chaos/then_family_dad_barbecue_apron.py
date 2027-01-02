# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_family_dad_barbecue_apron [family_chaos/after_family_dad_barbecue_apron.py]: ask_for_a_shot_at_the_grill on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_family_dad_barbecue_apron, when "ask_for_a_shot_at_the_grill" went well.

EVENT = {
    "id": "then_family_dad_barbecue_apron",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_family_dad_barbecue_apron",
        "option": "ask_for_a_shot_at_the_grill",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Tongs Are Yours",
    "description": "Since your **turn at the grill**, Dad has not stopped thinking about it. This morning he is sitting very firmly in a deckchair and holding out the tongs. 'I'm only here to watch,' he says. 'The whole lunch is yours.'",
    "options": [
        {
            "label": "Cook the whole lunch",
            "description": "Take command of the coals.",
            "critical_success": "Every sausage is golden. Dad falls asleep in the deckchair, which is the highest honour he has.",
            "success": "A fine lunch, start to finish. Dad only gets up twice.",
            "mild_success": "Lunch happens, a little late. Dad points at things from the chair.",
            "mild_failure": "Dad's advice never stops and neither does the smoke.",
            "failure": "The burgers are black outside and nearly raw in the middle. Dad takes the tongs back.",
            "critical_failure": "The whole tray goes over on to the lawn. Dad observes a minute's silence.",
            "effects": {"happiness": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Invent a signature sauce",
            "description": "Make it your own.",
            "critical_success": "Your sauce is so good that Dad writes it down and hides the paper in his wallet.",
            "success": "A tasty sauce. Dad asks for more and pretends he didn't.",
            "mild_success": "It's nice on some things. Not the things you put it on.",
            "mild_failure": "Dad tastes it, nods for a long time and reaches for the ketchup.",
            "failure": "It's mostly vinegar. Lunch is eaten dry.",
            "critical_failure": "It removes the pattern from a plate. Dad bans you from the spice rack.",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Share the tongs",
            "description": "Ask him to cook alongside you.",
            "critical_success": "You cook side by side without one argument, and nobody can believe it.",
            "success": "A happy afternoon of turning things together.",
            "mild_success": "You share nicely until the onions, where you disagree.",
            "mild_failure": "He takes over within a minute and you are on napkins.",
            "failure": "You both flip the same burger and it flies off over the fence.",
            "critical_failure": "A tug of war over the tongs ends with the grill on its side.",
            "effects": {"happiness": "+M", "stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
