# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_tourists_group_photo [alien_abduction/tourists_group_photo.py]: offer_to_show_them_the_sights on a big win (in 5 to 14 days)
# --- End of story links ---

# The Second Coach

EVENT = {
    "id": "alien_second_coach",
    "title": "The Second Coach",
    "description": "Word of your tour has got round the galaxy. A second coach of small grey tourists has pulled up outside, then a third. They'd like the roundabout, please.",
    "after": {
        "event": "alien_tourists_group_photo",
        "option": "offer_to_show_them_the_sights",
        "outcome": "big_win",
        "in_days": [
            5,
            14,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Give the tour with a flag",
            "description": "An umbrella will do.",
            "critical_success": "Fifty-four tourists, not one lost. The tips fill the umbrella.",
            "success": "A brisk, proud tour and a respectable hatful of tips.",
            "mild_success": "You lose two in the chip shop, but they're happy there.",
            "mild_failure": "The roundabout is being mown and they're devastated.",
            "failure": "You count them back on and there's one extra. It's a gnome.",
            "critical_failure": "They trample the roundabout's flower bed, and the bill comes to you.",
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Sell them souvenirs",
            "conduct": "selfish",
            "description": "Anything with a clock on.",
            "critical_success": "They buy every postcard in town and your old egg timer, which they call a masterpiece.",
            "success": "A brisk trade in tea towels.",
            "mild_success": "They mostly want to look.",
            "mild_failure": "They pay in buttons from their own planet. Nice buttons.",
            "failure": "They want refunds on a souvenir that was a pebble.",
            "critical_failure": "The council asks to see your permit to sell things in the street.",
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Hide behind the curtains",
            "description": "Tour's over.",
            "critical_success": "They admire your closed curtains as a local custom, photograph them and leave a little present.",
            "success": "They wait, shrug and find the roundabout on their own.",
            "mild_success": "They ring the bell for a while.",
            "mild_failure": "One of them waves through the letterbox.",
            "failure": "They picnic on your lawn until you come out.",
            "critical_failure": "They put your house on the tour.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
