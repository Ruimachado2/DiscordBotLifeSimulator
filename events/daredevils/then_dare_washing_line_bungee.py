# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_washing_line_bungee [daredevils/after_dare_washing_line_bungee.py]: put_up_a_no_socks_sign on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_washing_line_bungee, when "put_up_a_no_socks_sign" went badly.

EVENT = {
    "id": "then_dare_washing_line_bungee",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_washing_line_bungee",
        "option": "put_up_a_no_socks_sign",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Great Woolly Mountain",
    "description": "Your **no socks sign** did not go as hoped. Your doorstep is still collecting woolly things, and it's time to do something with the lot.",
    "options": [
        {
            "label": "Make a giant sock monster",
            "description": "Stitch first, ask later.",
            "critical_success": "He's magnificent. The town gives him the best spot at the fair, and you get a prize ribbon and some money.",
            "success": "A cheerful beast that everyone wants to hug.",
            "mild_success": "He's lopsided but lovable.",
            "mild_failure": "His head keeps falling off.",
            "failure": "He smells exactly as you'd think.",
            "critical_failure": "An owner spots a sock in his ear and wants it back, and compensation.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hold a swap on the green",
            "description": "Bring one, take one.",
            "critical_success": "Neighbours find pairs lost for years. There are tears, hugs and not one sock left over.",
            "success": "A busy, friendly morning clears most of it.",
            "mild_success": "Half the pile goes.",
            "mild_failure": "People bring more than they take.",
            "failure": "It rains on everything.",
            "critical_failure": "Two people claim the same sock and the green divides.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Bag them for the jumble sale",
            "description": "Somebody else's problem, nicely.",
            "critical_success": "The jumble sale sells a lot and you're thanked in the newsletter, with a hamper.",
            "success": "Gone by lunchtime. Your step is visible again.",
            "mild_success": "Most are taken.",
            "mild_failure": "The bag splits on the way.",
            "failure": "They're returned to you with a note.",
            "critical_failure": "Your own best pair was in the bag.",
            "effects": {"stress": "-M"},
            "failure_effects": {"fitness": "-XS"},
            "conduct": "kind",
        },
    ],
}
