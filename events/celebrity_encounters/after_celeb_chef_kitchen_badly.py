# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_chef_kitchen [celebrity_encounters/celebrity_chef_kitchen.py]: free_the_lobster on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_chef_kitchen, when "free_the_lobster" went badly.

EVENT = {
    "id": "after_celeb_chef_kitchen_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_chef_kitchen",
        "option": "free_the_lobster",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Cooking Lessons",
    "description": "Your live lobster rescue on 'Hot Pan Panic' did not go to plan. Chef Florian Scorch has turned up in a cardigan, asking you to teach him **how to stay calm**.",
    "options": [
        {
            "label": "Teach him to breathe",
            "description": "In, out, no shouting",
            "critical_success": "He manages a whole omelette without a scream. He pays you handsomely and cries into it.",
            "success": "He only shouts once, at a whisk. Progress.",
            "mild_success": "He breathes very angrily, but he breathes.",
            "mild_failure": "He asks how long until he's calm, loudly.",
            "failure": "He says your breathing is undercooked.",
            "critical_failure": "He hurls a pan through your window, then sends half the cost.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Cook with him",
            "description": "Something with no legs",
            "critical_success": "You make a soup so good that he puts your name on his menu and pays you for it.",
            "success": "A nice meal and barely any flames.",
            "mild_success": "Edible, mostly.",
            "mild_failure": "He says your chopping is terrible.",
            "failure": "The blowtorch comes out again.",
            "critical_failure": "He sets the pan on fire and it burns your curtains.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Tell him to go home",
            "description": "You've had enough aprons",
            "critical_success": "He's shocked. Nobody has ever been so firm with him. He sends a food basket to show his respect.",
            "success": "He nods and goes, quietly. You feel powerful.",
            "mild_success": "He goes, but leaves a tray of something.",
            "mild_failure": "He stands in your garden saying what's wrong with your house.",
            "failure": "He makes a TV report about how rude you are.",
            "critical_failure": "He shouts your faults through the letterbox until everyone on your road knows them.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
