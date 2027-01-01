# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_christmas_lights [neighbours/christmas_lights.py]: join_in_with_your_own_display on a loss (in 2 to 8 days)
# May book:
#   then_neighbour_christmas_lights [neighbours/then_neighbour_christmas_lights.py]: hang_one_candle_lantern on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_christmas_lights, when "join_in_with_your_own_display" went badly.

EVENT = {
    "id": "after_neighbour_christmas_lights",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_christmas_lights",
        "option": "join_in_with_your_own_display",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Great Tangle",
    "description": "Your attempt at a rival light display **did not go to plan**. The neighbour has now appeared at the fence with a ladder, a spool of cable and a look of pity.",
    "options": [
        {
            "label": "Accept their help",
            "description": "Swallow your pride, pass the pliers.",
            "critical_success": "Together you build a display so fine that people bring flasks to look at it.",
            "success": "Your lights work at last, and you have a new friend.",
            "mild_success": "Most of them work. The rest are 'a feature'.",
            "mild_failure": "They redo everything to match theirs.",
            "failure": "They hand you the wrong end of the cable.",
            "critical_failure": "Between you, you black out both houses and spoil a freezer of food.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Try again alone",
            "description": "This time you have read the box.",
            "critical_success": "It blazes into life, perfect and tasteful, and your neighbour salutes from the roof.",
            "success": "A small, steady twinkle. Victory.",
            "mild_success": "One string works beautifully.",
            "mild_failure": "You wrap yourself to the ladder.",
            "failure": "A bulb pops and the rest follow in order.",
            "critical_failure": "The whole lot smoulders, takes your wreath and your front door with it, and you pay for both.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": -150},
        },
        {
            "label": "Hang one candle lantern",
            "description": "Call it the minimalist look.",
            "critical_success": "One warm lantern, and passers-by stop to say it's the loveliest thing on the road.",
            "success": "Simple, pretty and nothing to plug in.",
            "mild_success": "It looks a bit lonely, but nice.",
            "mild_failure": "The wind keeps blowing it out.",
            "failure": "Your neighbour asks when you're putting the rest up.",
            "critical_failure": "It is so dim that the postman walks into it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
