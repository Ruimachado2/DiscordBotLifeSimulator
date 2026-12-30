# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_chef_kitchen [celebrity_encounters/after_celeb_chef_kitchen.py]: open_it_in_style on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_chef_kitchen, when "open_it_in_style" went badly.

EVENT = {
    "id": "then_celeb_chef_kitchen",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_chef_kitchen",
        "option": "open_it_in_style",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Lionel Heard About It",
    "description": "Your **opening of the vegetarian menu** did not go smoothly. A damp postcard has arrived, signed with a single claw print, and on the back are the words 'Try again'.",
    "options": [
        {
            "label": "Host a supper in his honour",
            "description": "All vegetables, lots of them.",
            "critical_success": "It's so good that the restaurant asks to borrow your recipes and pays for them. A second postcard: a claw print, underlined.",
            "success": "A fine supper. You feel square with Lionel.",
            "mild_success": "The guests enjoy it, apart from the turnip course.",
            "mild_failure": "You burn the leeks.",
            "failure": "A guest asks if there's any prawn.",
            "critical_failure": "The pan catches fire and you're buying a new one.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Walk down to the shore",
            "description": "Say sorry to the sea.",
            "critical_success": "A wave deposits a perfect pearly shell at your feet. You're forgiven, handsomely.",
            "success": "You say your piece and feel much better.",
            "mild_success": "The sea takes it without comment.",
            "mild_failure": "A gull thinks you're talking to it.",
            "failure": "The tide comes in over your shoes.",
            "critical_failure": "Something nips your toe and you choose not to look.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Keep the postcard and move on",
            "description": "You can't please every crustacean.",
            "critical_success": "It looks lovely on the mantelpiece, and a visitor offers a surprising sum for it. You turn them down and feel rich anyway.",
            "success": "You sleep perfectly well.",
            "mild_success": "You only think of claws at bedtime.",
            "mild_failure": "You find the card has made the mantelpiece damp.",
            "failure": "Another one arrives.",
            "critical_failure": "Your whole post is damp for a week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
