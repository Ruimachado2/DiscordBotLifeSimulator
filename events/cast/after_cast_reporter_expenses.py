# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_reporter_expenses [cast/reporter_expenses.py]: offer_him_a_better_story on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows cast_reporter_expenses, when "offer_him_a_better_story" went badly.

EVENT = {
    "id": "after_cast_reporter_expenses",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_reporter_expenses",
        "option": "offer_him_a_better_story",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"reporter": "met"}, "flags": ["elected_councillor"]},
    "title": "All Those Ducks",
    "description": "You offered Gary a better story and it didn't work. This morning's front page says **'COUNCILLOR AND ALL THOSE DUCKS'**, over a picture of you looking guilty near a pond.",
    "options": [
        {
            "label": "Produce the ducks",
            "description": "All of them, with receipts.",
            "critical_success": "The ducks were for the school pond, every penny checks out, and the town cheers you in the street.",
            "success": "You show the receipts. The story sinks without a ripple.",
            "mild_success": "Most of the ducks are accounted for.",
            "mild_failure": "You're two ducks short and can't say why.",
            "failure": "The ducks refuse to be counted on camera.",
            "critical_failure": "A duck bites the mayor in front of the camera, and you're billed for him.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": -120},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"council": "-1"}},
        },
        {
            "label": "Pay the money back",
            "description": "Ducks and all.",
            "critical_success": "You pay it back with such grace that the paper turns round and calls you the last honest councillor.",
            "success": "Repaid. There's nothing left to print.",
            "mild_success": "Repaid, though they print the cheque.",
            "mild_failure": "You pay back the wrong amount.",
            "failure": "You pay it back, and the paper calls it 'ROYAL MONEY TO KEEP PEOPLE QUIET'.",
            "critical_failure": "There's no money for your payment, and that's on the front page.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-M",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Wear a disguise",
            "description": "Hide until people forget the story.",
            "critical_success": "You go about as a visiting duck inspector so well that you're offered a fee for an inspection.",
            "success": "Nobody knows you, and by Friday nobody cares.",
            "mild_success": "Only the postie recognises you.",
            "mild_failure": "Your false beard is in the next edition.",
            "failure": "The geese take your disguise as an insult.",
            "critical_failure": "You're photographed dressed as a duck.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"geese": "-1"}},
        },
    ],
}
