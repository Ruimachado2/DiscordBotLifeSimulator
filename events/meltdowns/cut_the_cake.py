# A meltdown beside the never-stale cake.

EVENT = {
    "id": "meltdown_cut_the_cake",
    "title": "The Knife",
    "description": "MELTDOWN. It's been that sort of week. The Cake That Never Goes Stale is sitting there, nine tiers of it, being perfect at you.",
    "meltdown": True,
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["item_artefact_cake"],
    },
    "options": [
        {
            "label": "Cut it",
            "description": "At last.",
            "critical_failure": "It screams. So do you. Then it heals over, and it wasn't even a nice slice.",
            "failure": "The knife sticks and you wrestle it to the floor.",
            "mild_failure": "A thin slice and instant regret.",
            "mild_success": "You eat a slice in silence. It helps.",
            "success": "It's the best thing you've ever tasted. Everything is fine.",
            "critical_success": "Every slice grows back. You may cry, happily, for ever.",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "flags": ["-item_artefact_cake"],
            },
            "critical_success_sets": {
                "flags": ["item_artefact_cake"],
            },
            "effects": {
                "stress": "-L",
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Put the knife down",
            "description": "Walk to the garden.",
            "critical_failure": "You throw the knife through the shed window.",
            "failure": "You walk back in and lick the icing.",
            "mild_failure": "You shout at a shrub instead.",
            "mild_success": "It passes.",
            "success": "You come back calm, and the cake seems grateful.",
            "critical_success": "You've never felt so strong. The cake glows.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
