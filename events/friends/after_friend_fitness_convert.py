# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_fitness_convert [friends/fitness_convert.py]: come_to_the_finish_line_with_snacks on a loss (in 2 to 8 days)
# May book:
#   then_friend_fitness_convert [friends/then_friend_fitness_convert.py]: run_it_with_them_instead on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_fitness_convert, when "come_to_the_finish_line_with_snacks" went badly.

EVENT = {
    "id": "after_friend_fitness_convert",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_fitness_convert",
        "option": "come_to_the_finish_line_with_snacks",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Snack Officer, Second Attempt",
    "description": "Your **snack duty at the 5K** went wrong. Your running friend has forgiven you in a brave voice and signed you up again. It is a ten kilometre race this time.",
    "options": [
        {
            "label": "Run the snacks like a mission",
            "description": "Lists, timers, flasks.",
            "critical_success": "Your stall is flawless. Your friend crosses the line into a warm flapjack and weeps.",
            "success": "Right place, right time, plenty left. All is forgiven.",
            "mild_success": "The tea is cold but you are there.",
            "mild_failure": "You set up at the start and they finish across town.",
            "failure": "A dog gets the sausage rolls.",
            "critical_failure": "The wind takes your whole table into the path of the leaders.",
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Run it with them instead",
            "description": "Prove yourself.",
            "critical_success": "You get round beside them, chatting all the way. They have never been happier.",
            "success": "You finish together, red and proud.",
            "mild_success": "You manage six kilometres and meet them at the end.",
            "mild_failure": "You slow them down and the watch complains.",
            "failure": "A sharp pain in your side at kilometre one, and a long walk.",
            "critical_failure": "You go the wrong way and they spend their race looking for you.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Say no this time",
            "description": "Kindly but firmly.",
            "critical_success": "They are relieved. They want a picnic with you more than a race.",
            "success": "They understand and save you a medal photo.",
            "mild_success": "They understand, in a small voice.",
            "mild_failure": "Their watch records a sad morning and they send it to you.",
            "failure": "They say they knew you would, which stings.",
            "critical_failure": "They tell the whole running club about the last time.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "conduct": "honest",
        },
    ],
}
