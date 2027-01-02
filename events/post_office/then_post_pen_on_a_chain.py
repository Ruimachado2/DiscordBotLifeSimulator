# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_post_pen_on_a_chain [post_office/after_post_pen_on_a_chain.py]: take_her_some_biscuits on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_post_pen_on_a_chain, when "take_her_some_biscuits" went well.

EVENT = {
    "id": "then_post_pen_on_a_chain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_post_pen_on_a_chain",
        "option": "take_her_some_biscuits",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Behind the Counter",
    "description": "Your biscuits softened the postmistress. She now has to pop out for an hour, and asks if you'd **mind the counter** for her.",
    "options": [
        {
            "label": "Mind it properly",
            "description": "Stamps, scales, smiles",
            "critical_success": "The queue has never moved so fast. She comes back, is amazed and pays you from the biscuit tin with interest.",
            "success": "A smooth hour and a grateful postmistress.",
            "mild_success": "You manage, apart from one parcel.",
            "mild_failure": "You weigh your own elbow.",
            "failure": "You sell second class as first.",
            "critical_failure": "You stamp everything, including the pen, and must pay for the stamps.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Reorganise her shelves",
            "description": "A surprise for her",
            "critical_success": "Everything is perfectly in order, she weeps with joy and you may use her kettle whenever you like.",
            "success": "She likes it, after a moment.",
            "mild_success": "She moves half of it back.",
            "mild_failure": "She can't find a thing.",
            "failure": "The parcel shelf collapses.",
            "critical_failure": "The parcel shelf collapses on a parcel marked very fragile.",
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "failure_effects": {"stress": 20},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Politely refuse",
            "description": "That pen is still there",
            "critical_success": "She respects your caution and sends you home with half the biscuits and a warm word.",
            "success": "She shuts for lunch instead. No harm done.",
            "mild_success": "She shuts, sighing.",
            "mild_failure": "She goes anyway and leaves you standing there.",
            "failure": "The queue decides you work there.",
            "critical_failure": "A card appears in the window about people who won't help.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
