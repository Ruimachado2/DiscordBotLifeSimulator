# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_goose_donation [charity_shop/goose_donation.py]: open_the_parcel on extreme success (in 2 to 7 days)
# May book:
#   thrift_milk_every_morning [charity_shop/milk_every_morning.py]: give_it_a_sensible_order on high success (in 2 to 6 days)
# --- End of story links ---

# Follows the medal from the goose's parcel.

EVENT = {
    "id": "thrift_outranked_goose",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_goose_donation",
        "option": "open_the_parcel",
        "outcome": "critical_success",
        "in_days": [2, 7],
    },
    "once": True,
    "title": "You Are the Goose's Boss",
    "description": "A goose stands to attention on your path, like a soldier. It has seen your medal. It is standing very straight, waiting for your orders.",
    "options": [
        {
            "label": "Give it a sensible order",
            "description": "Something small.",
            "critical_success": "It guards your post so well that a lost letter with cash in it turns up. It salutes and hands it over.",
            "success": "'Fetch the milk.' It fetches the milk. This is a good arrangement.",
            "mild_success": "It does half the order with great seriousness.",
            "mild_failure": "It takes you literally.",
            "failure": "It passes the order to forty colleagues.",
            "critical_failure": "It turns out you've ordered an attack on the post office. You have to explain.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Tell it to rest",
            "key": "stand_it_down",
            "description": "'At ease', as soldiers say.",
            "critical_success": "It's so moved that it gives you its own button before marching off.",
            "success": "A crisp salute, and it goes home.",
            "mild_success": "It goes off duty on your lawn.",
            "mild_failure": "There is no goose honk that means 'at ease'. You try several.",
            "failure": "It thinks you've thrown it out of the army in shame.",
            "critical_failure": "Its bosses arrive to ask what it did wrong. All forty of them.",
            "effects": {"stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Admit you got it from a charity shop",
            "conduct": "honest",
            "description": "Honesty is the best policy.",
            "critical_success": "The goose says that's how everybody gets one, and takes you to tea.",
            "success": "It thinks about this, then shrugs the way only a goose can.",
            "mild_success": "It's disappointed but remains polite.",
            "mild_failure": "It asks to see the receipt.",
            "failure": "It takes one of your shoes while they investigate.",
            "critical_failure": "You pretended to be an army officer. They take that very seriously.",
            "effects": {"social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
    ],
}
