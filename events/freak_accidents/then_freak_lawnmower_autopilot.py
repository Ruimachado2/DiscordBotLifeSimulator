# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_lawnmower_autopilot [freak_accidents/after_freak_lawnmower_autopilot.py]: reprogram_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_lawnmower_autopilot, when "reprogram_it" went badly.

EVENT = {
    "id": "then_freak_lawnmower_autopilot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_lawnmower_autopilot",
        "option": "reprogram_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Owner's Plan",
    "description": "Your **tinkering with the robot lawnmower** did not do the trick. Its owner has come round in slippers. 'It won't listen to me either,' he says. 'Have you got any ideas? Please.'",
    "options": [
        {
            "label": "Build it a pen",
            "description": "Fence the beast in.",
            "critical_success": "A splendid pen. It circles contentedly inside and he pays you for your trouble.",
            "success": "The pen holds. Ankles everywhere are safe.",
            "mild_success": "It holds, apart from one corner you should watch.",
            "mild_failure": "You've built the pen round yourself.",
            "failure": "It mows under the fence.",
            "critical_failure": "It mows the fence, the posts and the toe of one of your shoes.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Talk to it kindly",
            "description": "Perhaps it's lonely.",
            "critical_success": "Its light turns green. It was lonely. It now follows the postman instead, who adores it.",
            "success": "It listens, blinks twice and trundles home.",
            "mild_success": "It calms down until it spots your socks.",
            "mild_failure": "It beeps over everything you say.",
            "failure": "You crouch to reassure it and it takes a lace.",
            "critical_failure": "It chases you both round the garden until the battery dies, which takes three hours.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Hide its charging lead",
            "description": "A short, sneaky plan.",
            "critical_success": "It dozes off on the spot, and the owner, much relieved, takes you out for lunch.",
            "success": "By noon its battery is flat. Lovely quiet.",
            "mild_success": "It has enough charge for one last attack.",
            "mild_failure": "It has a spare. Nobody knew.",
            "failure": "It finds you, and the lead, in the shed.",
            "critical_failure": "The owner catches you with the lead and tells the street you're a thief.",
            "critical_failure_effects": {"social": -35},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
