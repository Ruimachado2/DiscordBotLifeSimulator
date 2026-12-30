# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_inflatable_gorilla [freak_accidents/after_freak_inflatable_gorilla.py]: check_the_ropes_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_inflatable_gorilla, when "check_the_ropes_first" went well.

EVENT = {
    "id": "then_freak_inflatable_gorilla",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_inflatable_gorilla",
        "option": "check_the_ropes_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Head of Ropes",
    "description": "Your **careful check of the gorilla's ropes** has not gone unnoticed. The showroom manager now wants you as Official Rope Inspector for the summer sale, which features a forty-foot inflatable octopus.",
    "options": [
        {
            "label": "Take the job",
            "description": "Eight legs, many knots.",
            "critical_success": "Not one tentacle shifts all summer and he pays you a splendid bonus.",
            "success": "Steady knots, steady wage, happy octopus.",
            "mild_success": "One leg flaps about but the rest behave.",
            "mild_failure": "You lose count at leg six.",
            "failure": "A tentacle escapes and pats a customer on the head.",
            "critical_failure": "The octopus breaks loose and takes the bunting, the flag and a wing mirror you must pay for.",
            "effects": {"money": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Teach the salesmen knots",
            "description": "Pass on the craft.",
            "critical_success": "They master it in an hour and give you a box of chocolates the size of a door.",
            "success": "A good lesson. The octopus is safe in many hands.",
            "mild_success": "Most of them get it. One just does bows.",
            "mild_failure": "They would rather sell cars.",
            "failure": "One ties his own tie to the guy rope.",
            "critical_failure": "They tie you to the octopus as a joke that goes on too long.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Retire on a high",
            "description": "One inflatable is enough.",
            "critical_success": "The manager is so touched that he gives you a tiny purple gorilla and a generous voucher.",
            "success": "You bow out with everybody's good wishes.",
            "mild_success": "He accepts, and asks you to just glance at it now and then.",
            "mild_failure": "He rings you twice a day about knots.",
            "failure": "The octopus goes up with no inspector and you can't stop watching it.",
            "critical_failure": "The octopus drifts past your window, one leg raised in reproach.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
