# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_pothole [bureaucracy/council_pothole.py]: fill_it_in_yourself on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_pothole, when "fill_it_in_yourself" went well.

EVENT = {
    "id": "after_council_pothole_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_pothole",
        "option": "fill_it_in_yourself",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pothole Requests",
    "description": "People have heard that you filled that pothole yourself and it held. There's now **a queue of people** on your step, each describing their own hole.",
    "options": [
        {
            "label": "Do the rounds",
            "description": "Bucket and trowel",
            "critical_success": "Ten holes, ten triumphs. Everyone gives a little money and you do very well.",
            "success": "The street is smooth and you're given lots and lots of tea.",
            "mild_success": "Most are done. One was deeper than they said.",
            "mild_failure": "You fill one that somebody was using for something.",
            "failure": "You trip into number six.",
            "critical_failure": "You fill a drain cover shut and the flooding is put down to you.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Sell the recipe",
            "description": "The secret is in the mix",
            "critical_success": "Your leaflet sells out. Even the council quietly buys a copy.",
            "success": "A few sales and a modest glow.",
            "mild_success": "One person buys it and lends it to everyone.",
            "mild_failure": "Your mix never sets for anyone else.",
            "failure": "You've left out the water.",
            "critical_failure": "Someone's drive turns to porridge and they want money back, with extra.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send them to the council",
            "description": "Form an orderly queue",
            "critical_success": "They march down together and the council fixes every hole in a week. You're the hero who organised it.",
            "success": "They go. Some even get an answer.",
            "mild_success": "They go, grumbling, past your pothole.",
            "mild_failure": "They come back with forms and want help.",
            "failure": "The council sends them back to you, officially.",
            "critical_failure": "The council says you've been fixing roads without permission and orders you to come in.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
