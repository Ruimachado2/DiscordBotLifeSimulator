# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_royal_summons [geese/royal_summons.py]: say_you_ve_a_prior_engagement on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_royal_summons, when "say_you_ve_a_prior_engagement" went badly.

EVENT = {
    "id": "after_geese_royal_summons",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_royal_summons",
        "option": "say_you_ve_a_prior_engagement",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Keeper of the Royal Diary",
    "description": "You told the Goose King's herald you had a prior engagement, and he did not care for it one bit. Now a small goose with spectacles and a ledger has arrived to **check your diary**.",
    "options": [
        {
            "label": "Show a very full diary",
            "description": "Fill in the gaps, fast",
            "critical_success": "Your diary is so magnificent that the keeper asks you to organise the king's. She pays up front for advice.",
            "success": "She reads every entry, sniffs and stamps you 'genuinely busy'.",
            "mild_success": "She accepts most of it, but queries 'hair wash' on three nights running.",
            "mild_failure": "The ink is still wet. She notices.",
            "failure": "You've written 'sofa' on every day until spring. She is unmoved.",
            "critical_failure": "You've double-booked yourself with the king himself. She underlines it twice.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"geese": "-2"}, "failure": {"geese": "-1"}},
        },
        {
            "label": "Own up and apologise",
            "description": "You just didn't fancy the boat",
            "critical_success": "She's never heard anything so brave. The king sends a small loaf to say all is forgiven.",
            "success": "She notes the apology and closes the ledger.",
            "mild_success": "Forgiven, on condition that you bow to the next three geese you meet.",
            "mild_failure": "She makes you say it again, slower, for the record.",
            "failure": "The apology is filed under 'late'.",
            "critical_failure": "She reads your apology aloud in the street, in a silly voice.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Keep her busy with tea",
            "description": "A full keeper asks fewer questions",
            "critical_success": "Three cups and a scone later she has forgotten why she came, and leaves you her good pencil.",
            "success": "She dozes off in the armchair and tiptoes out, embarrassed.",
            "mild_success": "She enjoys the tea and only checks as far as Wednesday.",
            "mild_failure": "She takes her tea with seed cake. You have none.",
            "failure": "She spills it in the ledger and blames you.",
            "critical_failure": "She likes it so much that she books herself in daily and eats all your biscuits.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
