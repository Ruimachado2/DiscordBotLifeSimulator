# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_soup_weather_machine [inventions/soup_weather_machine.py]: make_it_rain_soup_on_the_town on a win (in 4 to 12 days)
# --- End of story links ---

# The street wants the soup rain back.

EVENT = {
    "id": "invent_soup_seconds",
    "title": "The Street Would Like Seconds",
    "once": True,
    "after": {
        "event": "invent_soup_weather_machine",
        "option": "make_it_rain_soup_on_the_town",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "description": "There's a queue at your gate, all holding bowls. People have heard about the day it rained soup. A man has a ladle. A woman has made a list of which flavour comes on which day, with tomato on Mondays. They'd like to know when the next shower is due.",
    "options": [
        {
            "label": "Do tomato, by popular demand",
            "description": "Turn the dial and hope.",
            "critical_success": "A warm tomato drizzle, with croutons, exactly over the bowls. They carry you on their shoulders around the street.",
            "success": "Tomato at twelve, on the dot. Everyone goes home full.",
            "mild_success": "It's more of a tomato mist.",
            "mild_failure": "It's Spanish cold soup. There are complaints.",
            "failure": "It's oxtail, on the vicar.",
            "critical_failure": "Minestrone, at speed. Several hats are lost and you're sent the bills.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Charge by the bowl",
            "description": "The sky isn't free.",
            "critical_success": "They pay, queue twice and bring their cousins. It's the most profitable cloud in the county.",
            "success": "You make a nice bit of money. Nobody complains much.",
            "mild_success": "You sell a few bowls before the cloud wanders off.",
            "mild_failure": "The man with the ladle sells his own soup for less.",
            "failure": "The soup comes out thin and they want refunds.",
            "critical_failure": "A man from the council wants to see your soup licence.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Make them a pan the ordinary way",
            "description": "No weather involved.",
            "critical_success": "It's so good they forget all about the sky. You're asked for the recipe by a food magazine.",
            "success": "You put a big pot on the garden wall. A lovely afternoon.",
            "mild_success": "It's fine. 'Not as good as rain,' says someone.",
            "mild_failure": "You run out at number nine.",
            "failure": "You burn the bottom and they can tell.",
            "critical_failure": "The pan handle comes off.",
            "checks": {"happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Say the machine has retired",
            "description": "Draw the curtains.",
            "critical_success": "They say goodbye to it, with speeches, and leave a card and a very nice soup pot on the step.",
            "success": "They drift off, clutching their bowls.",
            "mild_success": "They leave the rota, in case you change your mind.",
            "mild_failure": "They put up tents and stay.",
            "failure": "They bang spoons until dusk.",
            "critical_failure": "Somebody climbs the fence and turns the dial himself.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
