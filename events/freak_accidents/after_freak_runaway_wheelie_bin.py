# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_runaway_wheelie_bin [freak_accidents/runaway_wheelie_bin.py]: step_calmly_aside on a win (in 2 to 8 days)
# May book:
#   then_freak_runaway_wheelie_bin [freak_accidents/then_freak_runaway_wheelie_bin.py]: return_it_to_its_owner on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_runaway_wheelie_bin, when "step_calmly_aside" went well.

EVENT = {
    "id": "after_freak_runaway_wheelie_bin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_runaway_wheelie_bin",
        "option": "step_calmly_aside",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Bin Returns",
    "description": "You **stepped calmly aside** and that runaway bin missed you. It seems to have respected that. This morning it is at your door, lid slightly open, waiting.",
    "options": [
        {
            "label": "Take it for walks",
            "description": "A bin of your own.",
            "critical_success": "It rolls beside you like a loyal hound and finds a lost banknote in the gutter.",
            "success": "A nice brisk walk. It clatters happily.",
            "mild_success": "It keeps stopping at other bins.",
            "mild_failure": "It pulls you towards every hill.",
            "failure": "It bolts, with you attached to the handle.",
            "critical_failure": "It gets into a fight with a recycling box and you pay for both lids.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Return it to its owner",
            "description": "Somebody misses it.",
            "critical_success": "The owner is overjoyed and bakes you a whole tray of flapjacks.",
            "success": "You find number 8, who is very grateful.",
            "mild_success": "The owner takes it back without looking up.",
            "mild_failure": "Nobody will admit to it.",
            "failure": "It follows you home again, twice.",
            "critical_failure": "The owner says you took it on purpose and tells the street.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Challenge it again",
            "description": "Best of three.",
            "critical_success": "You step aside so beautifully that the bin tips its lid to you. A crowd applauds.",
            "success": "Another clean dodge. Honours to you.",
            "mild_success": "A narrow miss. You call it a draw.",
            "mild_failure": "It pretends to go left, then goes the other way.",
            "failure": "It clips you and does a little spin.",
            "critical_failure": "It brings the glass recycling with it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
    ],
}
