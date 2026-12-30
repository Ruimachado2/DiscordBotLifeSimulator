# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tub_owner [food_disasters/tub_owner.py]: cook on a win (in 4 to 10 days)
# --- End of story links ---

# The replacement was good enough to get about.

EVENT = {
    "id": "tub_supper",
    "followup_only": True,
    "once": True,
    "after": {"event": "tub_owner", "option": "cook", "in_days": [4, 10], "outcome": "win"},
    "title": "Word About Your Soup",
    "description": "Mrs Bellweather has told everyone about your cooking. There are **thirty people with bowls** outside, and one has brought a tablecloth.",
    "options": [
        {
            "label": "Open a supper club",
            "description": "Charge at the door.",
            "critical_success": "It's the hottest table in Little Bracing. You make a small fortune in one night.",
            "success": "A good night, and a good takings tin.",
            "mild_success": "You do a little better than break even, with soup left.",
            "mild_failure": "You run out at bowl nine.",
            "failure": "The inspector of soups arrives.",
            "critical_failure": "Thirty people are unwell and want their money and yours.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-L"},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+L"},
        },
        {
            "label": "Feed them for nothing",
            "description": "Pull up a chair.",
            "critical_success": "They leave so happy that they pass a hat round without being asked, and name the soup after you.",
            "success": "The whole street eats together.",
            "mild_success": "Most of them eat.",
            "mild_failure": "The bread runs out.",
            "failure": "They want seconds, and thirds.",
            "critical_failure": "They never leave.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {"success": {"neighbours": "+2"}, "mild_success": {"neighbours": "+1"}},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Turn out the lights",
            "description": "Nobody's home.",
            "critical_success": "They leave offerings on the step and go.",
            "success": "They give up.",
            "mild_success": "They give up after an hour.",
            "mild_failure": "They sing outside.",
            "failure": "They look through the letterbox at you.",
            "critical_failure": "They cook on your lawn.",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
