# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_minibar_grudge [travel_mishaps/minibar_grudge.py]: argue_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_minibar_grudge, when "argue_with_it" went well.

EVENT = {
    "id": "after_travel_minibar_grudge_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_minibar_grudge",
        "option": "argue_with_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Legal Aid for Fridges",
    "description": "Word travels between appliances. They've heard you **got the better of a minibar**, and your own fridge has cleared its throat.\n\n'A friend of mine,' it says coldly, 'a chest freezer at the chippy, is in a dispute about fish fingers. We require counsel.'",
    "options": [
        {
            "label": "Take the case",
            "description": "You've a gift for this.",
            "critical_success": "You're magnificent. The freezer is cleared of all charges, and the chip shop owner pays your fee with a smile and a supper.",
            "success": "You win, and there are chips.",
            "mild_success": "A settlement: half the fish fingers and an apology.",
            "mild_failure": "The freezer changes its story mid-hearing.",
            "failure": "You lose, and the appliances think you didn't try.",
            "critical_failure": "The freezer defrosts in protest all over the shop, and you're asked to mop and pay.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": -100},
            "standing": {
                "critical_success": {"appliances": "+2"},
                "success": {"appliances": "+1"},
                "failure": {"appliances": "-1"},
                "critical_failure": {"appliances": "-2"},
            },
            "critical_failure_effects": {"stress": 20},
        },
        {
            "label": "Arrange a peaceful talk",
            "description": "Both sides, round a table.",
            "critical_success": "By closing time the freezer and the chippy are the best of friends, and you're toasted by every toaster in town.",
            "success": "They shake on it, as best they can.",
            "mild_success": "A truce until the weekend.",
            "mild_failure": "Nobody will sit down, the freezer least of all.",
            "failure": "You're shut in the walk-in cold store while they shout.",
            "critical_failure": "It ends with the chippy unplugging everyone.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-2"},
            },
        },
        {
            "label": "Decline politely",
            "description": "One minibar was enough.",
            "critical_success": "The fridge understands, and confides that it's relieved. It makes ice in the shape of little hearts.",
            "success": "It accepts your answer, coolly.",
            "mild_success": "It accepts, and turns itself up a notch.",
            "mild_failure": "Your milk goes off early.",
            "failure": "The light stays off for a week.",
            "critical_failure": "It reads your late-night snacking record aloud to visitors.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "standing": {"critical_failure": {"appliances": "-2"}},
        },
    ],
}
