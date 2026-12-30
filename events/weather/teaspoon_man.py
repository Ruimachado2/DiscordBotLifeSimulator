# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_rainbow_owner [weather/rainbow_owner.py]: offer_him_a_swap on a win (in 4 to 12 days)
# May book:
#   wx_teaspoon_bread [weather/wx_teaspoon_bread.py]: invite_him_for_soup on a win (in 4 to 12 days)
# --- End of story links ---

# He Wants the Matching Set

EVENT = {
    "id": "wx_teaspoon_man",
    "after": {
        "event": "wx_rainbow_owner",
        "option": "offer_him_a_swap",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "He Wants the Matching Set",
    "description": "The very small man in the green waistcoat is back, holding your teaspoon. It is "
    "lonely, he says. Such a spoon comes from a family, and he would like to meet the "
    "rest of it.",
    "options": [
        {
            "label": "Open the cutlery drawer",
            "description": "Introduce everyone.",
            "critical_success": "He is so delighted by the sugar tongs that he pays for them "
            "with more gold than they've ever seen.",
            "success": "He takes a fork and a ladle and pays you fairly. Fairly, for him.",
            "mild_success": "He takes two spoons and leaves a button and a half.",
            "mild_failure": "He says your forks are common.",
            "failure": "He takes the lot and pays in promises.",
            "critical_failure": "He takes the drawer. The actual drawer.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Invite him for soup",
            "description": "Where he can see them all at work.",
            "critical_success": "Over the soup he tells you where the next rainbow will land, "
            "and you feel marvellous for a week.",
            "success": "A very cheerful lunch, with an excellent story about a skip.",
            "mild_success": "He approves of the soup but not of the bread.",
            "mild_failure": "He slurps for an hour and a half.",
            "failure": "The teaspoon falls in and he accuses you of drowning it.",
            "critical_failure": "He has thirds, then fourths, then your shopping money for the "
            "walk home.",
            "effects": {"social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say it's an only spoon",
            "description": "Poor orphan.",
            "critical_success": "He weeps openly and swears to raise it as his own.",
            "success": "He accepts the sad news and leaves quietly.",
            "mild_success": "He believes you, but peers past you into the kitchen.",
            "mild_failure": "A clatter from the drawer gives you away.",
            "failure": "He counts your spoons through the window, out loud.",
            "critical_failure": "Every spoon you own goes with him in the night, singing.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
