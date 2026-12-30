# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_penny_falls [seaside/penny_falls.py]: feed_it_your_change on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows sea_penny_falls, when "feed_it_your_change" went badly.

EVENT = {
    "id": "after_sea_penny_falls_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_penny_falls",
        "option": "feed_it_your_change",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Closing for Winter",
    "description": "Your change is still somewhere in **the Penny Falls**, under the plush octopus. Now the arcade is shutting for the winter, and the attendant is coming round with the key to empty the machines.\n\nYou take a personal interest.",
    "options": [
        {
            "label": "Ask for your money back",
            "description": "Some of that heap is yours.",
            "critical_success": "The attendant has a soft heart. You get a whole paper cup of coins and the octopus, too.",
            "success": "He counts you out a fair handful for your trouble.",
            "mild_success": "You get a token for a free go in the spring.",
            "mild_failure": "He says it doesn't work like that, and shows you the sign that says so.",
            "failure": "He laughs so much that the other stallholders come to see.",
            "critical_failure": "You're barred from the arcade until the clocks go forward.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Help him empty it",
            "description": "Many hands, heavy heap.",
            "critical_success": "He pays you for the afternoon and gives you first pick of the prizes. It's the octopus, obviously.",
            "success": "A sore back and a fair wage.",
            "mild_success": "You're paid mostly in foreign coins and one button.",
            "mild_failure": "You carry the bags all afternoon and get a stick of rock.",
            "failure": "You drop a bag, and spend the evening on your knees under the machines.",
            "critical_failure": "The heap comes down on you at last, and you're bruised in coin shapes.",
            "effects": {"fitness": "+S", "money": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Say goodbye to the octopus",
            "description": "Let it go. Properly.",
            "critical_success": "You make your peace, and feel light and free. On the way out you find a note on the boards.",
            "success": "A quiet nod between you. You walk home cured.",
            "mild_success": "You manage it, though you look back twice.",
            "mild_failure": "It winks. You're hooked again, at least in your head.",
            "failure": "You get oddly tearful in front of the change booth.",
            "critical_failure": "You shake its hand through the hatch and get stuck until the key arrives.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
