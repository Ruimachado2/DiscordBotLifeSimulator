# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_school_haunted_photocopier [school/after_school_haunted_photocopier.py]: launch_a_new_range on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_school_haunted_photocopier, when "launch_a_new_range" went well.

EVENT = {
    "id": "then_school_haunted_photocopier",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_school_haunted_photocopier",
        "option": "launch_a_new_range",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Picture Day",
    "description": "Your **new range of faces found buyers**, and the news has reached the man who takes the school photos. He has set up in the hall and wants to know which expression you'll be giving him.",
    "options": [
        {
            "label": "Give him the full range",
            "description": "One of everything",
            "critical_success": "He is so inspired that he puts your set in his shop window and pays you a modelling fee.",
            "success": "He takes a dozen photos and calls you a natural.",
            "mild_success": "He gets one good one, where you look somewhere between pleased and about to burp.",
            "mild_failure": "You pull Delighted and Appalled at the same time.",
            "failure": "Your face locks on Suspicious, and that's the official photo.",
            "critical_failure": "You sneeze mid-range, knock over the backdrop and are asked to pay for the tear.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "One sensible smile",
            "description": "Stop while you're winning",
            "critical_success": "It's the best school photo anyone at home has ever seen. It goes straight into the good frame.",
            "success": "A nice, normal picture. People are startled.",
            "mild_success": "Nearly sensible, apart from one eyebrow.",
            "mild_failure": "Your sensible smile comes out as polite alarm.",
            "failure": "You blink for all four attempts.",
            "critical_failure": "He says it's the least convincing face of the day and books you a retake at lunch.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell tips on posing",
            "description": "Share the craft",
            "critical_success": "The whole queue takes your advice, the photos are superb, and grateful classmates shower you with coins and crisps.",
            "success": "Several people pay a few pence to learn Mysterious.",
            "mild_success": "A couple of takers, both wanting Normal.",
            "mild_failure": "Your pupils all pull the same face, and it's yours.",
            "failure": "A teacher shuts down your stall before the first lesson.",
            "critical_failure": "The entire year poses as you, and you're blamed for the reprint.",
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
