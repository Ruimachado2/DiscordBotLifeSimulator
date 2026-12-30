# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_fun_run [fitness/fun_run.py]: walk_it_in_fancy_dress on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_fun_run, when "walk_it_in_fancy_dress" went badly.

EVENT = {
    "id": "after_fitness_fun_run",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_fun_run",
        "option": "walk_it_in_fancy_dress",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Banana Remembers",
    "description": "Your **banana costume** had a very hard day at the fun run. It has been drying on the line ever since. This morning a letter arrives from the charity: would the banana please visit the children who saw everything?",
    "options": [
        {
            "label": "Put the banana back on",
            "description": "It's still a bit damp.",
            "critical_success": "The children are overjoyed, and the charity collects a record amount in your name.",
            "success": "A warm welcome, much hugging and only mild itching.",
            "mild_success": "It goes well, apart from the smell.",
            "mild_failure": "You walk into the doorframe first thing.",
            "failure": "The children want to hear the worst bit again, with actions.",
            "critical_failure": "The zip breaks and you wear it home, on the bus, for good measure.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Send a drawing instead",
            "description": "A banana's life in crayon.",
            "critical_success": "Your comic is so good they print it and pay you for it.",
            "success": "The children colour it in and send one back.",
            "mild_success": "It's pinned up, though they thought it was a moon.",
            "mild_failure": "Your banana looks like a slipper.",
            "failure": "The post loses it.",
            "critical_failure": "It's printed with your worst moment on the front.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Retire the banana",
            "description": "Some fruit has served enough.",
            "critical_success": "You donate it, someone else wears it brilliantly and you get the credit.",
            "success": "It goes to a good home.",
            "mild_success": "It goes to the charity shop, which hesitates.",
            "mild_failure": "You miss it more than expected.",
            "failure": "It comes back, in a taxi, which you pay for.",
            "critical_failure": "The dog from the run finds it in your bin and brings it through the house.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
