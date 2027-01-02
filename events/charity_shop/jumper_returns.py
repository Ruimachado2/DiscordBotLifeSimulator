# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_donation_bag [charity_shop/donation_bag.py]: hand_it_all_in on a win (in 2 days)
# --- End of story links ---

# Your Jumper in the Window

EVENT = {
    "id": "thrift_jumper_returns",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_donation_bag",
        "option": "hand_it_all_in",
        "outcome": "win",
        "in_days": 2,
    },
    "title": "Your Jumper in the Window",
    "description": "The jumper you gave to the charity shop is in the window, on a shop dummy with no head, under a card saying 'Vintage. Much loved.' It looks fantastic. It never looked like that on you.",
    "options": [
        {
            "label": "Buy it back",
            "description": "Forget your pride and pay.",
            "critical_success": "It fits better than ever, and in the sleeve is a winning scratch card somebody left during a try-on.",
            "success": "You're reunited. It cost more than you'd like, and it's worth every penny.",
            "mild_success": "You get it back, though it now smells of a stranger's soup.",
            "mild_failure": "You buy it, then a man called Keith claims he saw it first and you end up sharing custody.",
            "failure": "You buy it back, and after one wash it would only fit a teapot.",
            "critical_failure": "You rush into the window and knock over the dummy, the display and the roof over the shop door.",
            "effects": {"money": "-S", "happiness": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Admire it and walk on",
            "description": "It's living its best life.",
            "critical_success": "A stranger buys it, sees you watching and says it's the best thing that's happened to them all year. You float home.",
            "success": "You give it a small wave. Growth.",
            "mild_success": "You manage to walk on, on the third attempt.",
            "mild_failure": "You walk on into a lamp post, still looking back.",
            "failure": "You're found an hour later with your nose against the glass.",
            "critical_failure": "A passer-by thinks you're planning to rob the shop and tells the volunteers.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "checks": {"stress": -1},
            "difficulty": "easy",
        },
        {
            "label": "Suggest they raise the price",
            "description": "Your jumper deserves better.",
            "critical_success": "It sells at auction for a fortune for charity. The shop throws a party in your honour, everyone wants to meet the person behind the famous jumper, and you leave with a dozen new friends.",
            "success": "They double it. You're obscurely proud.",
            "mild_success": "They add fifty pence and call it a compromise.",
            "mild_failure": "They ask whether you'd like to volunteer or just shout.",
            "failure": "They ask you to leave, and you're not even buying anything.",
            "critical_failure": "Offended, they throw your jumper in the rags box while you watch.",
            "critical_success_effects": {"social": 35},
            "effects": {"social": "+S", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
