# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_mug_civilisation [home_life/mug_civilisation.py]: pretend_you_never_saw_it on a loss (in 5 to 12 days)
# --- End of story links ---

# The Forgotten Mug

EVENT = {
    "id": "home_forgotten_mug",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Forgotten Mug",
    "description": (
        "Behind the bed, you find a mug. It has been there a while. A "
        "pale green fur has taken hold, and it is, you suspect, more "
        "organised than you are.\n\n"
        "The mug sits there, quietly, as if it has been waiting for this conversation."
    ),
    "options": [
        {
            "label": "Wash it with great courage",
            "description": "Gloves. Bleach. Bravery.",
            "critical_success": "The mug comes up gleaming. You feel renewed, and use it for tea all week.",
            "success": "A good scrub and the mug is as good as new. So is your mood.",
            "mild_success": "The mug is clean but has a permanent faint smell. You keep it for pens.",
            "mild_failure": "You scrub for ages and the stain wins. The mug is now a plant pot.",
            "failure": "You gag all the way through and need a lie-down afterwards.",
            "critical_failure": "The mug slips and the contents land on your trainers. They never recover.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bin the whole thing",
            "description": "Goodbye, mug. You had a good run.",
            "critical_success": "The mug goes in the bin and you feel a deep, simple joy.",
            "success": "Gone. The room smells better and you are only sad for a moment.",
            "mild_success": "Gone, though you spend the evening wondering where the other mugs are.",
            "mild_failure": "You bin it and then remember it was your favourite mug.",
            "failure": "The bin bag splits and the mug's contents spill everywhere.",
            "critical_failure": "You miss the bin and the mug smashes on the floor. Now there is mould and china everywhere.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hunt for the other mugs",
            "description": "There is never just one.",
            "critical_success": "You find nine mugs and return them to the kitchen. The cupboard sighs with relief.",
            "success": "You find five more mugs and one very old teaspoon. It is a good haul.",
            "mild_success": "You find three mugs and a set of keys you were sure had been stolen.",
            "mild_failure": "You find two mugs, a plate and a crust, and you feel less proud than before.",
            "failure": "You find so many mugs you can no longer believe it was ever your room.",
            "critical_failure": "You find a mug that is not yours, and you do not want to know whose it is.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Pretend you never saw it",
            "description": "Some mugs are best left in peace.",
            "critical_success": "You close your eyes and walk away, and the world does not end. The mug stays humble.",
            "success": "You push the bed back. Out of sight, out of mind.",
            "mild_success": "You push the bed back. The mug stays on your mind, a little.",
            "mild_failure": "You can't stop thinking about it, and it grows in your imagination.",
            "failure": "The smell begins to drift out at night, and you lie there knowing you were too scared.",
            "critical_failure": "A visitor finds the mug and tells everyone. You are now 'the one with the mug'.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
