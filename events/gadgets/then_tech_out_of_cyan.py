# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_out_of_cyan [gadgets/after_tech_out_of_cyan.py]: apologise_to_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_out_of_cyan, when "apologise_to_it" went well.

EVENT = {
    "id": "then_tech_out_of_cyan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_out_of_cyan",
        "option": "apologise_to_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Printer's Novel",
    "description": "Your **apology to the printer** settled it down. It has been quiet ever since, until this morning, when a title page slid out. It appears to have written a novel, and it would like your opinion.",
    "options": [
        {
            "label": "Read the whole thing",
            "description": "All four hundred pages.",
            "critical_success": "It's wonderful. A publisher pays handsomely and the printer thanks you in the front.",
            "success": "A surprisingly moving story about a paper jam.",
            "mild_success": "Good in parts, and the parts are short.",
            "mild_failure": "It's mostly test pages.",
            "failure": "You give up at chapter two and it knows.",
            "critical_failure": "The ink cartridges run dry halfway and you're buying new ones.",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer gentle edits",
            "description": "With a soft pencil.",
            "critical_success": "It takes every note and whirrs with delight. From now on your own letters print beautifully.",
            "success": "A happy afternoon of crossing things out together.",
            "mild_success": "It accepts the small changes and keeps the dragon.",
            "mild_failure": "It takes one comma very personally.",
            "failure": "It reprints the lot with your notes in red.",
            "critical_failure": "It refuses to print anything of yours again until you say sorry to chapter six.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Say you're more of a film person",
            "description": "Get out of it.",
            "critical_success": "It's so inspired that it prints you a flip book (a tiny cartoon), and it's charming.",
            "success": "It takes it well and starts on a second book for itself.",
            "mild_success": "It sulks briefly, then whirrs on.",
            "mild_failure": "It prints a film script.",
            "failure": "It prints your excuse at the size of a door.",
            "critical_failure": "It prints the novel anyway, one page a minute, all night.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
