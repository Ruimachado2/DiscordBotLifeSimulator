# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_lookalike_judge [celebrity_encounters/after_celeb_lookalike_judge.py]: settle_it_with_a_sing_off on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_lookalike_judge, when "settle_it_with_a_sing_off" went badly.

EVENT = {
    "id": "then_celeb_lookalike_judge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_lookalike_judge",
        "option": "settle_it_with_a_sing_off",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Elvises Make Amends",
    "description": "Your **lookalike sing-off** went badly wrong. Fourteen Elvises are back, without the sparkly costumes, looking sorry. They'd like to make it up to the street and need ideas.",
    "options": [
        {
            "label": "Have them tidy the gardens",
            "description": "No hip dancing needed.",
            "critical_success": "Every lawn is perfect by teatime. The neighbours are delighted and thank you for it.",
            "success": "The street looks smart and the complaining stops.",
            "mild_success": "They do half the street and sing over the rest.",
            "mild_failure": "They mow the wrong things.",
            "failure": "One digs up a prize flower.",
            "critical_failure": "They prune a fence, and you're paying for it.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Book them for a tea dance",
            "description": "Quietly, and by daylight.",
            "critical_success": "The hall is packed, the pensioners are thrilled and the takings are yours to share.",
            "success": "A gentle, lovely afternoon.",
            "mild_success": "It's almost quiet enough.",
            "mild_failure": "Only two agree on how fast to sing.",
            "failure": "One does the splits and stays there.",
            "critical_failure": "The big tea pot gets knocked over in the middle of a slow song.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Send them on their way",
            "description": "Forgiven. Goodbye.",
            "critical_success": "They're so touched they leave you a very beautiful, sparkly tea pot cover.",
            "success": "Off they go, humming softly.",
            "mild_success": "They go, after one quick verse.",
            "mild_failure": "They insist on apologising in harmony.",
            "failure": "They won't leave without a group hug.",
            "critical_failure": "The farewell song brings the neighbours out again.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
