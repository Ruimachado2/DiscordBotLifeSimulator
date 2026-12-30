# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_hammock_flip [freak_accidents/hammock_flip.py]: turn_it_into_a_stretch on a loss (in 2 to 8 days)
# May book:
#   then_freak_hammock_flip [freak_accidents/then_freak_hammock_flip.py]: go_to_the_class on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_hammock_flip, when "turn_it_into_a_stretch" went badly.

EVENT = {
    "id": "after_freak_hammock_flip",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_hammock_flip",
        "option": "turn_it_into_a_stretch",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Hanging Yoga",
    "description": "Your attempt to turn a hammock mishap into a stretch **ended badly**. Word got round, and a woman in leggings has put a leaflet through the door: HANGING YOGA. WE CAN HELP.",
    "options": [
        {
            "label": "Go to the class",
            "description": "Hang with professionals.",
            "critical_success": "You invert like a sleepy bat and float out feeling brand new. The teacher offers you the front row.",
            "success": "A gentle hour upside down, and everything feels looser.",
            "mild_success": "You manage one pose and a long rest.",
            "mild_failure": "You are wrapped up like a parcel until the class ends.",
            "failure": "You spin slowly for twenty minutes, facing the biscuits.",
            "critical_failure": "The beam creaks, everyone looks at you and you are refunded nothing.",
            "effects": {"fitness": "+M", "health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Practise on solid ground",
            "description": "Stay on the floor.",
            "critical_success": "The floor turns out to be excellent. You discover a perfect stretch and an hour of peace.",
            "success": "A sensible routine that feels good.",
            "mild_success": "You stretch a bit and nap a lot.",
            "mild_failure": "You find you cannot get up again for a while.",
            "failure": "You roll into the furniture.",
            "critical_failure": "You knock a shelf of ornaments onto yourself.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bin the leaflet",
            "description": "No more hanging.",
            "critical_success": "You have the calmest afternoon of the year, entirely the right way up.",
            "success": "You stay on the ground and are content.",
            "mild_success": "You think about the leaflet more than you expected.",
            "mild_failure": "Another leaflet arrives, with a drawing of you.",
            "failure": "The woman in leggings arrives to discuss it.",
            "critical_failure": "The class relocates to the tree outside and waves at you, upside down.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
