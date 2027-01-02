# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_fitness_convert [friends/fitness_convert.py]: come_to_the_finish_line_with_snacks on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_fitness_convert, when "come_to_the_finish_line_with_snacks" went well.

EVENT = {
    "id": "after_friend_fitness_convert_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_fitness_convert",
        "option": "come_to_the_finish_line_with_snacks",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Club Caterer",
    "description": "Your finish line snacks went down so well that your running friend has told the entire club. They've voted you **official refreshment officer** for the big ten-miler, and nobody asked you first.",
    "options": [
        {
            "label": "Do a proper spread",
            "description": "Flapjacks, oranges and a very large urn.",
            "critical_success": "Runners beat their personal bests just to get to your table, and the club pays you handsomely.",
            "success": "A splendid spread. Your costs are covered and then some.",
            "mild_success": "It all goes, and you break even.",
            "mild_failure": "You run out halfway through the field.",
            "failure": "Rain gets into the flapjacks.",
            "critical_failure": "The urn tips over, the table goes and you pay for a new one.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hand out bananas",
            "description": "One fruit for each runner, job done.",
            "critical_success": "A runner calls your banana 'life-changing' and you're given a medal for simplicity.",
            "success": "Quick, cheap and much appreciated.",
            "mild_success": "Fine. They're bananas.",
            "mild_failure": "They were green.",
            "failure": "A skin on the ground brings down the leader.",
            "critical_failure": "Three runners go down on skins and the club wants a word.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Run it instead",
            "description": "Quit the snack job by joining the race.",
            "critical_success": "You jog the whole thing and finish with a snack still in your pocket. Your friend is overjoyed.",
            "success": "You make it round and feel wonderful.",
            "mild_success": "You walk the last three miles.",
            "mild_failure": "You're overtaken by a man in a teapot costume.",
            "failure": "You pull something at mile two.",
            "critical_failure": "You collapse beside the empty refreshment table that you were meant to fill.",
            "effects": {"fitness": "+L"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
