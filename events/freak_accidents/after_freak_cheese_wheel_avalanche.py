# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_cheese_wheel_avalanche [freak_accidents/cheese_wheel_avalanche.py]: help_the_cheese_man on a loss (in 2 to 8 days)
# May book:
#   then_freak_cheese_wheel_avalanche [freak_accidents/then_freak_cheese_wheel_avalanche.py]: bring_a_cheeseboard on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_cheese_wheel_avalanche, when "help_the_cheese_man" went badly.

EVENT = {
    "id": "after_freak_cheese_wheel_avalanche",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_cheese_wheel_avalanche",
        "option": "help_the_cheese_man",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Cheese Inquiry",
    "description": "Your effort to **help the cheese man** during the great avalanche did not go well. The market committee is now holding an inquiry. Your name is on the witness list, spelled nearly right.",
    "options": [
        {
            "label": "Tell them what happened",
            "description": "The whole truth.",
            "critical_success": "Your account is so clear that the committee thanks you and blames the slope, unanimously.",
            "success": "They believe you. The slope gets the blame.",
            "mild_success": "They believe most of it and write 'hmm' beside the rest.",
            "mild_failure": "You muddle the order of the cheeses and seem suspicious.",
            "failure": "The honey man speaks after you, at length.",
            "critical_failure": "The committee decides you are the problem and sends you a bill for one wheel.",
            "effects": {"social": "+S", "intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Build a model of the hill",
            "description": "Use science to prove it.",
            "critical_success": "Your model, with real crackers, proves everything. The cheese man weeps with gratitude.",
            "success": "The model convinces them that nobody could have stopped it.",
            "mild_success": "The model works on the second go.",
            "mild_failure": "The model slope is flat, which helps nobody.",
            "failure": "The committee eats the evidence.",
            "critical_failure": "Your model sets off a small second avalanche across the table and onto the chairman.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Bring a cheeseboard",
            "description": "Win hearts.",
            "critical_success": "The inquiry turns into a party and nobody can remember what it was about.",
            "success": "They are too full to be cross.",
            "mild_success": "They enjoy it, then carry on with the inquiry, slowly.",
            "mild_failure": "You serve a rival's cheese. The cheese man notices.",
            "failure": "They say it is a bribe, while still chewing it.",
            "critical_failure": "The stilton gets loose and the hall has to be cleared, at your expense.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
