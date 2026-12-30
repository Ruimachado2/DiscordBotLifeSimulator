# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_protein_ritual [gym_chads/protein_ritual.py]: make_your_own_to_look_professional on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_protein_ritual, when "make_your_own_to_look_professional" went badly.

EVENT = {
    "id": "after_gym_chads_protein_ritual",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_protein_ritual",
        "option": "make_your_own_to_look_professional",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Shake School",
    "description": "Your home-made shake is still talked about in hushed voices. Tiny Desmond, who is not tiny, has arrived with a blender and a kind face to give you **remedial shake lessons**.",
    "options": [
        {
            "label": "Pay attention",
            "description": "Scoop, liquid, lid",
            "critical_success": "You master it so completely that your shake goes on the gym board, in gold pen.",
            "success": "A smooth, sensible shake. Desmond dabs his eyes.",
            "mild_success": "Drinkable, with only two lumps.",
            "mild_failure": "You forget the lid.",
            "failure": "You add the oats to the motor instead of the jug.",
            "critical_failure": "The blender leaves this world in a puff of smoke, taking your worktop finish with it.",
            "effects": {"health": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
        {
            "label": "Put the kettle on instead",
            "description": "Some people are tea people",
            "critical_success": "Desmond has never had a proper cup of tea. It changes him. He tells every chad you're a genius.",
            "success": "You swap recipes and both enjoy the afternoon.",
            "mild_success": "He likes it, but puts a scoop of powder in.",
            "mild_failure": "He politely crushes the mug by accident.",
            "failure": "He thinks you're turning your back on the circle.",
            "critical_failure": "He tries to make you tea in the blender.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Invent something new again",
            "description": "Third time lucky, or second",
            "critical_success": "Somehow it's delicious. A health shop offers to buy the recipe on the spot.",
            "success": "It's green, it's lovely and it stays in the glass.",
            "mild_success": "It tastes of pond, but Desmond says pond is good for you.",
            "mild_failure": "It sets solid.",
            "failure": "It turns a colour that neither of you can name.",
            "critical_failure": "It bubbles over, runs under the door and has to be mopped up by a team.",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
