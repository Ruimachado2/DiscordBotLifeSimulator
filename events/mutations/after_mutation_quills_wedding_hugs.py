# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_quills_wedding_hugs [mutations/quills_wedding_hugs.py]: offer_high_fives_only on a win (in 2 to 8 days)
# --- End of story links ---

# Follows mutation_quills_wedding_hugs, when "offer_high_fives_only" went well.

EVENT = {
    "id": "after_mutation_quills_wedding_hugs",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mutation_quills_wedding_hugs",
        "option": "offer_high_fives_only",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["mut_quills"]},
    "title": "The Civic High Five",
    "description": "Everyone loved your high fives at that wedding. The council has heard, and wants you to **teach the mayor** a way to say hello without hugging, before his grand party.",
    "options": [
        {
            "label": "Coach him properly",
            "description": "Wrist firm, eyes on the palm",
            "critical_success": "{mayor} high-fives two hundred guests flawlessly and the town pays you a handsome fee.",
            "success": "He picks it up well. The reception is a jolly success.",
            "mild_success": "He manages, though he keeps saying 'five'.",
            "mild_failure": "He goes in for a hug out of habit and regrets it.",
            "failure": "He misses, repeatedly, on the front page.",
            "critical_failure": "He swings his arm back so far that his mayor's chain goes through a window.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Invent an elbow tap",
            "description": "Something more fit for a leader",
            "critical_success": "The Little Bracing Tap is copied all over the county. It is written in the council records for ever.",
            "success": "Simple, dignified, spike-free.",
            "mild_success": "It catches on with one councillor.",
            "mild_failure": "It looks like a chicken dance.",
            "failure": "You tap him with a quill.",
            "critical_failure": "The demonstration pins his sleeve to yours for the whole of the national anthem.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Say people with quills don't do this",
            "key": "say_quills_don_t_do_civic",
            "description": "You've had enough big parties",
            "critical_success": "They respect it so much that they send you the reception buffet instead.",
            "success": "Fair enough, says the council. A quiet night in.",
            "mild_success": "They agree, but want a diagram.",
            "mild_failure": "They send a form asking why.",
            "failure": "The mayor turns up himself, arms wide.",
            "critical_failure": "He hugs you anyway, and bills you for the ruined sash.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-1"}},
        },
    ],
}
