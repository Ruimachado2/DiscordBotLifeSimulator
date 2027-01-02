# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_sentient_toaster [inventions/invent_sentient_toaster.py]: negotiate_a_fair_contract on a win (in 2 to 8 days)
# --- End of story links ---

# Follows invent_sentient_toaster, when "negotiate_a_fair_contract" went well.

EVENT = {
    "id": "after_invent_sentient_toaster",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_sentient_toaster",
        "option": "negotiate_a_fair_contract",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Kettle Would Like a Word",
    "description": "Crumbles signed your contract, and in the kitchen news travels fast. Now the **kettle wants one too**. It has steamed its demands onto the window, spelling and all.",
    "options": [
        {
            "label": "Draw up a fair deal",
            "description": "Descaling and Sundays off",
            "critical_success": "The kettle is so happy it boils in seconds and hums while it does it. Your bills come down.",
            "success": "A fair deal. Excellent tea follows.",
            "mild_success": "It signs, but only boils what you ask for politely.",
            "mild_failure": "It wants every clause read aloud, twice.",
            "failure": "Crumbles finds out the kettle got a better deal.",
            "critical_failure": "The fridge, the iron and the blender arrive with their lawyers.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"appliances": "+2"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Let Crumbles handle it",
            "description": "One workers' leader to another",
            "critical_success": "Crumbles makes peace in the whole kitchen, better than the United Nations ever could.",
            "success": "They sort it out between them by lunchtime.",
            "mild_success": "Settled, though Crumbles takes a commission in crumpets.",
            "mild_failure": "They argue about who plugs in where.",
            "failure": "Crumbles takes the kettle's side.",
            "critical_failure": "They go on a joint strike and you brush your teeth with cold tea.",
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Buy a quieter kettle",
            "description": "Start afresh with something silent",
            "critical_success": "The old kettle retires happily to the shed and the new one is perfect. It was in the sale.",
            "success": "A silent kettle. Bliss.",
            "mild_success": "It's quiet, but slow.",
            "mild_failure": "The new one has opinions as well.",
            "failure": "Crumbles won't speak to a traitor. Breakfast is very cold and quiet.",
            "critical_failure": "Every machine stops working to support them and the freezer lets everything thaw.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {
                "success": {"appliances": "-1"},
                "mild_success": {"appliances": "-1"},
                "mild_failure": {"appliances": "-1"},
                "failure": {"appliances": "-2"},
                "critical_failure": {"appliances": "-2"},
            },
        },
    ],
}
