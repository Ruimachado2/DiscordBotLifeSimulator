# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_pothole [bureaucracy/council_pothole.py]: fill_it_in_yourself on a loss (in 2 to 8 days)
# May book:
#   then_council_pothole [bureaucracy/then_council_pothole.py]: get_the_street_to_back_you on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_pothole, when "fill_it_in_yourself" went badly.

EVENT = {
    "id": "after_council_pothole",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_pothole",
        "option": "fill_it_in_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Return of the Pothole",
    "description": "Your **home-made pothole repair** did not turn out as planned. A highways officer has come with a measuring wheel and a form headed 'Unauthorised Surfacing'.",
    "options": [
        {
            "label": "Confess and ask for lessons",
            "description": "Own up, shovel in hand",
            "critical_success": "He's so charmed that he shows you the secret art of pressing tar flat and forgets the whole matter.",
            "success": "He lets you off and mends it properly.",
            "mild_success": "He lets you off after a long talk about grit.",
            "mild_failure": "He makes you dig it all out again.",
            "failure": "You drop the heavy road tool on his toe.",
            "critical_failure": "You're charged for the repair, the form and the wheel.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Blame natural forces",
            "description": "Roads move, don't they",
            "critical_success": "He agrees it is clearly a geological event and writes you up as a witness.",
            "success": "He shrugs and puts it down to frost.",
            "mild_success": "He half believes you.",
            "mild_failure": "He finds your shoe print and matches it on the spot.",
            "failure": "He has a photograph of you, with the shovel.",
            "critical_failure": "He brings workmates, and they're very good detectives of road tar.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
        },
        {
            "label": "Get the street to back you",
            "description": "It was for everyone",
            "critical_success": "The whole road turns out with flasks. He retreats and the council sends a proper crew.",
            "success": "Enough neighbours speak up to make him go away.",
            "mild_success": "A few back you, from behind their curtains.",
            "mild_failure": "They say it was entirely your idea.",
            "failure": "One of them brings up your recycling.",
            "critical_failure": "The street signs a statement, against you.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
