# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_front_step [geese/front_step.py]: raise_a_point_of_order on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_front_step, when "raise_a_point_of_order" went well.

EVENT = {
    "id": "after_geese_front_step_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_front_step",
        "option": "raise_a_point_of_order",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Residents' Meeting",
    "description": "News of how you spoke up at the goose committee has spread. The residents' association, which has been arguing about the hedge since spring, begs you to **come and do the same for them**.",
    "options": [
        {
            "label": "Chair the meeting",
            "description": "Take the little hammer.",
            "critical_success": "Hedge, bins and parking are all sorted in twelve minutes. They cheer and give you the spare money from the cake fund.",
            "success": "A brisk, fair meeting. The hedge is solved.",
            "mild_success": "You solve the hedge and lose the bins.",
            "mild_failure": "It runs past midnight.",
            "failure": "You lose control at the end, when anyone can bring up anything.",
            "critical_failure": "A fight breaks out over the biscuits and you break the hammer, which was an heirloom.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Find a clever gap in the rules",
            "key": "find_a_clever_loophole",
            "description": "Read the rules and jump on one.",
            "critical_success": "Rule 4b says the hedge was never anyone's problem. You're hailed as a genius.",
            "success": "Your point ends the argument.",
            "mild_success": "It buys everyone a month.",
            "mild_failure": "The clever rule you found turns out to be about boats.",
            "failure": "They vote that nobody may stop a meeting over the rules again.",
            "critical_failure": "The clever rule you found makes the hedge your job by law, and you have to pay to have it cut.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Invite the geese along",
            "description": "Let the experts handle it.",
            "critical_success": "The geese take over, rule on the hedge in one honk and everyone's too scared to disagree. Peace at last.",
            "success": "They settle it swiftly and leave.",
            "mild_success": "They settle it, then stay for biscuits.",
            "mild_failure": "They add eleven items of their own.",
            "failure": "They rule that the hedge is theirs.",
            "critical_failure": "They move in to the meeting room for good, and everyone blames you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "standing": {
                "critical_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
    ],
}
