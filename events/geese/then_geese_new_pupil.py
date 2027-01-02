# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_new_pupil [geese/after_geese_new_pupil.py]: win_it_round_with_snacks on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_new_pupil, when "win_it_round_with_snacks" went well.

EVENT = {
    "id": "then_geese_new_pupil",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_new_pupil",
        "option": "win_it_round_with_snacks",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Study Invitation",
    "description": "The goose you're paired with **loved your snacks**. Now it has handed you a card in very neat handwriting: you're invited to study at the pond after school. Bring nothing damp.",
    "options": [
        {
            "label": "Go and revise",
            "description": "Books on a lily pad, almost.",
            "critical_success": "Its friends make you practise until you know everything, and you come top of the year.",
            "success": "A solid hour. Facts go in and stay in.",
            "mild_success": "You learn a fair bit, mostly about rivers.",
            "mild_failure": "They revise entirely in honks.",
            "failure": "Your notes blow into the water.",
            "critical_failure": "You sit on someone's nest spot and are sent home with no books and one shoe.",
            "effects": {"intelligence": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Bring even better snacks",
            "description": "Keep the diplomacy going.",
            "critical_success": "The oat biscuits are a triumph. You're declared a friend of the whole class of geese.",
            "success": "A very happy study session, crumbs everywhere.",
            "mild_success": "They're enjoyed, then politely criticised.",
            "mild_failure": "There aren't enough to go round.",
            "failure": "Something in them is damp.",
            "critical_failure": "The goose thinks you believe it can be bought, and stops speaking to you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Suggest your house instead",
            "description": "Your own home.",
            "critical_success": "It arrives on the dot, helps you finish everything and leaves the place tidier than before.",
            "success": "A calm, useful evening at your table.",
            "mild_success": "It comes, and rearranges your pencils.",
            "mild_failure": "It comes early and waits on the step, looking unimpressed.",
            "failure": "It brings relatives.",
            "critical_failure": "It invites the whole pond and the carpet is never the same.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
