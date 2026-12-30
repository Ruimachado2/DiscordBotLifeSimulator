# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_big_update [gadgets/big_update.py]: learn_the_new_layout on a loss (in 2 to 8 days)
# May book:
#   then_tech_big_update [gadgets/then_tech_big_update.py]: ask_a_child_to_fix_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_big_update, when "learn_the_new_layout" went badly.

EVENT = {
    "id": "after_tech_big_update",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_big_update",
        "option": "learn_the_new_layout",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Help Mode",
    "description": "Your attempt to learn the new phone layout went badly wrong. The phone has noticed and switched itself into **Help Mode**, with a cheery cartoon tutor who won't leave the screen.",
    "options": [
        {
            "label": "Sit through the lesson",
            "description": "All forty-two parts.",
            "critical_success": "You pass with distinction and the tutor weeps and puts your old buttons back.",
            "success": "You learn where everything is. The tutor waves goodbye.",
            "mild_success": "You make it to part thirty. That's most of the useful ones.",
            "mild_failure": "The tutor keeps sending you back to the start.",
            "failure": "You doze off and it takes this as a yes to everything.",
            "critical_failure": "The lesson sets the phone to shout each button's name in public.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Ask a child to fix it",
            "description": "Any passing child will do.",
            "critical_success": "A child fixes it in four taps and teaches you a trick that delights you for days.",
            "success": "It's done in seconds. You are humbled but grateful.",
            "mild_success": "It's fixed, with a long, pitying look.",
            "mild_failure": "The child adds a game that sings.",
            "failure": "The child changes the language and wanders off.",
            "critical_failure": "The child's verdict is that there's no hope for you, and they are very sincere.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Flatter the tutor",
            "description": "Perhaps it's lonely.",
            "critical_success": "It's so touched that it retires happy and leaves the phone better than it found it.",
            "success": "It beams and lets you skip to the end.",
            "mild_success": "It takes the compliment and only pops up at mealtimes.",
            "mild_failure": "It decides you're best friends and won't stop chatting.",
            "failure": "It sees through you and sets a test.",
            "critical_failure": "It moves in for good and rings you to ask how your day was.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
