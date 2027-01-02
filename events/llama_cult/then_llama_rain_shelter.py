# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_rain_shelter [llama_cult/after_llama_rain_shelter.py]: look_after_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_rain_shelter, when "look_after_it" went well.

EVENT = {
    "id": "then_llama_rain_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_rain_shelter",
        "option": "look_after_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Keeper of the Canvas",
    "description": "You looked after the gazebo and handed it back more or less whole. The robes now trust you with something greater: **their tea urn**, for one night.",
    "options": [
        {
            "label": "Guard it with care",
            "description": "Sleep beside it",
            "critical_success": "You return it gleaming. They are overcome, and press a thank-you envelope into your hands.",
            "success": "Not a dent. They thank you with flapjacks.",
            "mild_success": "One small dent, which they call experience.",
            "mild_failure": "You wake with your arm asleep and the lid missing.",
            "failure": "It drips all night on your floor.",
            "critical_failure": "It topples, floods the room and needs a new tap.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -160},
        },
        {
            "label": "Make tea for the street",
            "description": "It's a shame to waste it",
            "critical_success": "Forty cups, forty new friends and a saucer full of coins nobody will take back.",
            "success": "A cheery afternoon of free tea.",
            "mild_success": "The tea is weak, but the company isn't.",
            "mild_failure": "You run out of milk at cup three.",
            "failure": "The urn takes all day to boil.",
            "critical_failure": "You blow every fuse on the street, mid-kettle.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Politely pass it on",
            "description": "Somebody else can have it",
            "critical_success": "They admire how little you think of yourself, and give you a jar of jam for it.",
            "success": "A neighbour takes it, gladly.",
            "mild_success": "They understand, but look a bit sad under their hoods.",
            "mild_failure": "You carry it up and down the road and find no takers.",
            "failure": "You hand it to the wrong neighbour.",
            "critical_failure": "Your stand-in loses it, and they all look at you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
