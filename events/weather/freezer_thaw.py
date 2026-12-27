# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_freezer_window [weather/freezer_window.py]: knock_politely on a win (in 6 to 15 days)
# May book:
#   wx_freezer_lodgers [weather/freezer_lodgers.py]: run_them_to_a_neighbour_s_freezer on a win (in 4 to 12 days)
# --- End of story links ---

# The Freezer Is Off

EVENT = {
    "id": "wx_freezer_thaw",
    "after": {
        "event": "wx_freezer_window",
        "option": "knock_politely",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "title": "The Freezer Is Off",
    "description": "Power cut. The freezer is dripping, the big hailstone is getting smaller by the minute, and all along its little windows the lights are on. Tiny people are carrying tiny furniture out onto the fish fingers.",
    "options": [
        {
            "label": "Run them to a neighbour's freezer",
            "description": "Hailstone in a tea cosy.",
            "critical_success": "Not a drip lost. That night the family leave you a heap of minute gold coins, which add up.",
            "success": "They're rehomed, safe and frosty. A tiny coin is left in your slipper.",
            "mild_success": "They arrive smaller, but in one piece.",
            "mild_failure": "You drop the piano. It was very small and very dear to them.",
            "failure": "The neighbour's freezer is full of peas, and there's a dispute.",
            "critical_failure": "You trip. The hailstone skates under the sofa and they have to camp out.",
            "effects": {"fitness": "+S", "happiness": "+M", "money": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Build them a new house from ice cubes",
            "description": "If the power comes back.",
            "critical_success": "Your ice palace is the talk of very small society.",
            "success": "A tidy little bungalow, frozen solid by teatime.",
            "mild_success": "The roof is wonky, but they're polite about it.",
            "mild_failure": "It's one room, and there are six of them.",
            "failure": "The walls stick to your fingers and come away with them.",
            "critical_failure": "It melts with their wedding photographs inside.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "difficulty": "hard",
        },
        {
            "label": "Hold an umbrella over the drips",
            "description": "And wait for the power.",
            "critical_success": "The power returns in a minute. They put up a tiny statue of you.",
            "success": "The lights come on and the hailstone holds. Everyone goes back indoors.",
            "mild_success": "You save the upstairs.",
            "mild_failure": "Your arm gives out at half time.",
            "failure": "It was a drip from below.",
            "critical_failure": "They move out in a huff and take the peas.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "difficulty": "easy",
        },
    ],
}
