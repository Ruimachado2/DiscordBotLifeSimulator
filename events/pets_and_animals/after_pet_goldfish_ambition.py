# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_goldfish_ambition [pets_and_animals/goldfish_ambition.py]: take_it_to_the_seaside on a win (in 2 to 8 days)
# --- End of story links ---

# Follows pet_goldfish_ambition, when "take_it_to_the_seaside" went well.

EVENT = {
    "id": "after_pet_goldfish_ambition",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_goldfish_ambition",
        "option": "take_it_to_the_seaside",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"pets": {"min": 1}},
    "title": "Now the Mountains",
    "description": "You took a goldfish in a captain's hat to see the sea. This morning the fridge magnets have been rearranged again: **'MY FRIEND WANTS TO SEE A MOUNTAIN'**. There's a tortoise on the doormat.",
    "options": [
        {
            "label": "Take it up a hill",
            "description": "The nearest thing to a mountain",
            "critical_success": "From the top the tortoise sheds a tear. A walker is so moved that he pays for your lunch and your bus home.",
            "success": "A grand view. One very contented tortoise.",
            "mild_success": "It's foggy, but the tortoise says it can tell.",
            "mild_failure": "The tortoise insists on walking. You're there till dark.",
            "failure": "You climb the wrong hill and it knows.",
            "deadly": "Outrun downhill by a tortoise",
            "critical_failure": "The tortoise rolls, on purpose, and you chase it all the way down. It stops at the bottom. You don't, on account of the quarry.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Build a mountain indoors",
            "description": "Cushions, a sheet and flour for snow",
            "critical_success": "It's so splendid that neighbours pay to see it, and the tortoise plants a tiny flag.",
            "success": "The tortoise conquers the sofa and is satisfied.",
            "mild_success": "It reaches the summit and asks if this is it.",
            "mild_failure": "The mountain collapses with the tortoise inside.",
            "failure": "The flour gets everywhere.",
            "critical_failure": "The fridge magnets now say 'FRAUD'. A lamp has also gone.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Remove all the magnets",
            "description": "No more holidays",
            "critical_success": "Silence. The tortoise settles under your radiator and becomes a calm, wise presence.",
            "success": "The requests stop.",
            "mild_success": "The tortoise leaves, with one long look.",
            "mild_failure": "It writes 'MOUNTAIN' in lettuce.",
            "failure": "The goldfish's friends start writing on the steamed mirror.",
            "critical_failure": "You wake to find the word spelt out on the lawn in your own cutlery.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "selfish",
        },
    ],
}
