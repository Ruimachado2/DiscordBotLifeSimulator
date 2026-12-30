# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_doughreen_day_out [food_disasters/doughreen_day_out.py]: introduce_her_to_the_bakery on a win (in 7 to 18 days)
# --- End of story links ---

# Part three of the sourdough: the bakery visit turns into a career.

EVENT = {
    "id": "food_doughreen_bakery_stall",
    "title": "Doughreen Has a Stall",
    "description": "The bakery has given Doughreen a trestle table at the Saturday market. She has made a sign, in flour. It says PEASANTS WELCOME. There is already a queue, and she is looking at you to see if you're going to help.",
    "once": True,
    "conditions": {"pets": {"min": 1}},
    "after": {
        "event": "food_doughreen_day_out",
        "option": "introduce_her_to_the_bakery",
        "outcome": "win",
        "in_days": [7, 18],
    },
    "options": [
        {
            "label": "Work the till",
            "description": "Somebody has to do the change.",
            "critical_success": "You sell out by ten. Doughreen splits the takings precisely in half and calls you 'valued peasant', which is a promotion.",
            "success": "A good morning's trade. Your apron is ruined and your pockets jingle.",
            "mild_success": "A few loaves go. Doughreen does most of the glaring.",
            "mild_failure": "You give the wrong change and Doughreen sighs like a deflating bun.",
            "failure": "The float goes missing under her somewhere. Neither of you wants to look.",
            "critical_failure": "You short-change the vicar. Doughreen makes you stand behind the van.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Let her run it herself",
            "description": "She's a grown loaf.",
            "critical_success": "She is a natural. By the afternoon she has a second stall, two staff and a waiting list, and she buys you a cake.",
            "success": "She manages beautifully and comes home with a bag of coins stuck to her side.",
            "mild_success": "She sells some and absorbs some.",
            "mild_failure": "A customer pinches a bit of her to take home. There are words.",
            "failure": "She insults the whole queue and they leave.",
            "critical_failure": "A man from environmental health calls her a hazard. She calls him a peasant. You pay the fine.",
            "effects": {"money": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Wave her off to live at the bakery",
            "description": "She has found her people.",
            "critical_success": "She hugs you until you're breathing flour, moves in above the ovens and sends a warm loaf every week for as long as you live.",
            "success": "A proud, soggy goodbye. The bakery promises you buns for life.",
            "mild_success": "She goes. The house is very quiet, and much cleaner.",
            "mild_failure": "She stays for one more night, to be sure. Then another.",
            "failure": "The bakery says she's too big for the flat above the ovens. Home she comes.",
            "critical_failure": "She thinks you're getting rid of her and fills the hallway in protest.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"pets": "-1"},
            "checks": {"social": 1},
        },
        {
            "label": "Teach her your best recipe",
            "description": "One baker to another.",
            "critical_success": "Master and dough. The loaf you make together wins a county prize and pays for a very good holiday.",
            "success": "She listens, for once. The stall becomes the talk of the market.",
            "mild_success": "She takes notes on herself.",
            "mild_failure": "She improves on your recipe and is unbearable about it.",
            "failure": "You argue about hydration until the market closes.",
            "critical_failure": "She takes your recipe, your stall and your apron.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conditions": {"experiences": ["master_baker"]},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
        },
    ],
}
