# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_landlord_sells [townsfolk/landlord_sells.py]: tell_pugh_to_take_it on a win (in 5 to 15 days)
# --- End of story links ---

# The new landlord, and the sausages.

EVENT = {
    "id": "town_fernsby_opening",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "town_landlord_sells",
        "option": "tell_pugh_to_take_it",
        "outcome": "win",
        "in_days": [5, 15],
    },
    "conditions": {"flags": ["new_landlord"]},
    "title": "Grand Reopening",
    "description": "The Dog and Duck is now **The Artisan Duck**. Landlord Fernsby offers you the first small expensive sausage, in front of the regulars, who remember Pugh.",
    "options": [
        {
            "label": "Declare it delicious",
            "description": "Loudly.",
            "critical_success": "Fernsby makes you the face of the sausage, for a fee.",
            "success": "Fernsby is delighted and you drink free all night.",
            "mild_success": "A free half.",
            "mild_failure": "The regulars stop talking to you.",
            "failure": "It's raw.",
            "critical_failure": "You choke and the regulars call it a judgement.",
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M", "health": "-XS"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Ask for the old menu back",
            "description": "Scratchings.",
            "critical_success": "Fernsby gives in, the regulars carry you round the bar and the sausages are never seen again.",
            "success": "Scratchings return on Fridays.",
            "mild_success": "One jar of pickled eggs returns.",
            "mild_failure": "Fernsby says scratchings are over.",
            "failure": "You're barred until Easter.",
            "critical_failure": "You're barred, and the regulars have switched to sausages.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Slip the sausage to a dog",
            "description": "There's always a dog.",
            "critical_success": "The dog belongs to a food critic, who writes it up, and Fernsby thinks you're a genius.",
            "success": "Nobody sees.",
            "mild_success": "The dog thinks about it.",
            "mild_failure": "The dog gives it back.",
            "failure": "The dog's owner sees.",
            "critical_failure": "The dog is sick on Fernsby, pointing somehow at you.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
