# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_grizelda_notes [demon/after_demon_grizelda_notes.py]: get_them_arguing_about_who_s_pettier on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Pib and Grizelda compare notes on the character.

EVENT = {
    "id": "demon_grizelda_notes",
    "title": "Comparing Notes",
    "description": "Pib is on your doorstep talking to a small grey cloud. 'And then,' he says, 'did you see what they did with the milk?' The cloud says it saw.",
    "weight": 3,
    "conditions": {
        "flags": ["demon_haunting"],
        "happened": [
            {
                "event": "altar_offering",
            },
        ],
    },
    "options": [
        {
            "label": "Defend yourself",
            "description": "Point by point.",
            "critical_failure": "They agree you're worse than either had thought, and start a joint list.",
            "failure": "Your shoelaces knot and your milk turns, at once.",
            "mild_failure": "Neither lets you finish a sentence.",
            "mild_success": "They agree you're right about a point or two.",
            "success": "You win on the milk. Both are impressed.",
            "critical_success": "They're so charmed that each agrees to leave your socks alone for good.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "goddess": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Get them arguing about who's pettier",
            "description": "Stand well back.",
            "critical_failure": "They decide to settle it on you.",
            "failure": "A demonstration follows, all over your kitchen.",
            "mild_failure": "It goes on all night.",
            "mild_success": "They're still at it when you slip away.",
            "success": "They're so busy that you get a whole peaceful day.",
            "critical_success": "Each tries to out-do the other in being nice. It's a wonderful, strange week.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": 20,
                "happiness": "-S",
            },
        },
    ],
}
