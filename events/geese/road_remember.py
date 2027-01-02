# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_road_march [geese/road_march.py]: honk_your_horn_of_a_voice_and_barge_through (in 5 to 12 days)
# --- End of story links ---

# You barged through, and they have long memories.

EVENT = {
    "id": "road_remember",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "geese_road_march",
        "option": "honk_your_horn_of_a_voice_and_barge_through",
        "in_days": [5, 12],
    },
    "title": "They Remember",
    "description": "You open your door to find **the whole column** stopped outside, three abreast, in no hurry at all. They recognise you from the main road.",
    "options": [
        {
            "label": "Apologise with bread",
            "description": "A lot of it.",
            "critical_success": "They're so satisfied that they leave you the contents of a lost property box.",
            "success": "They eat, and move on.",
            "mild_success": "They eat most of it, and linger.",
            "mild_failure": "It's the wrong bread.",
            "failure": "They eat it and stay.",
            "critical_failure": "They eat the bread, then the doormat.",
            "conduct": "kind",
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Barge through again",
            "description": "It worked once.",
            "critical_success": "You knock them over like bowling pins, and a goose drops a purse.",
            "success": "You're through before they blink.",
            "mild_success": "You're through, but without one shoe.",
            "mild_failure": "They're ready this time.",
            "failure": "You're marched to the pond and left there.",
            "critical_failure": "They take your front door with them.",
            "checks": {"fitness": 1},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"geese": "-1"}, "critical_success": {"geese": "-2"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Wait indoors, head bowed",
            "description": "Properly this time.",
            "critical_success": "They bow back. All is forgiven, with a gold egg cup to prove it.",
            "success": "After an hour, they go.",
            "mild_success": "After a day, they go.",
            "mild_failure": "You take a quick look out, and they see you.",
            "failure": "You're stuck for three days.",
            "critical_failure": "They move into the porch.",
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+L"},
        },
    ],
}
