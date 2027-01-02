# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_fork [paths/fork.py]: crime (in 2 to 5 days)
# Always books:
#   path_crime_2 [paths/crime_2.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The crime path, part 1 of 3.

EVENT = {
    "id": "path_crime_1",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_fork", "option": "crime", "in_days": [2, 5]},
    "conditions": {"flags": ["path_crime"]},
    "title": "A Lorry Of Garden Gnomes",
    "description": "Forty garden gnomes have **ended up with you**. They are stolen. One of them is looking at you.",
    "options": [
        {
            "label": "Sell them from your car",
            "key": "sell_them_at_the_car_boot",
            "description": "Quick.",
            "critical_success": "A collector buys the lot and asks for more.",
            "success": "They're gone by ten.",
            "mild_success": "You shift most of them. The rest live with you.",
            "mild_failure": "A buyer pays in tokens.",
            "failure": "The owner is at the next stall.",
            "critical_failure": "The gnomes were evidence.",
            "checks": {"social": 1},
            "effects": {"money": "+L", "stress": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put them all back",
            "description": "In the night.",
            "critical_success": "Every owner leaves you a reward, not knowing it was you to begin with.",
            "success": "All home by dawn. You feel lighter.",
            "mild_success": "Some go to the wrong gardens.",
            "mild_failure": "You're seen in a flowerbed.",
            "failure": "You drop one. It screams, you think.",
            "critical_failure": "They follow you back.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Walk away from all this",
            "description": "The other doors stay shut.",
            "critical_success": "They give you a send-off so good you keep the presents.",
            "success": "A clean break, and a good night's sleep.",
            "mild_success": "They let you go, sulkily.",
            "mild_failure": "You leave, but forget your coat and have to go back.",
            "failure": "It takes four meetings before you're allowed to leave.",
            "critical_failure": "They take it badly and follow you about for a week.",
            "choice_sets": {"flags": ["-path_crime"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
