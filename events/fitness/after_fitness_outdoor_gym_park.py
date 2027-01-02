# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_outdoor_gym_park [fitness/outdoor_gym_park.py]: chat_to_the_pensioner on a loss (in 2 to 8 days)
# May book:
#   then_fitness_outdoor_gym_park [fitness/then_fitness_outdoor_gym_park.py]: bring_her_a_cake on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_outdoor_gym_park, when "chat_to_the_pensioner" went badly.

EVENT = {
    "id": "after_fitness_outdoor_gym_park",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_outdoor_gym_park",
        "option": "chat_to_the_pensioner",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "She Has Plans For You",
    "description": "That chat with the **pensioner at the outdoor gym** went badly for you. She has remembered every detail and is now waiting by the green machines with a whistle.",
    "options": [
        {
            "label": "Do her training",
            "key": "submit_to_her_training",
            "description": "Do as you are told.",
            "critical_success": "She declares you her finest pupil in thirty years and gives you a flask of tea.",
            "success": "A hard morning, and you feel marvellous afterwards.",
            "mild_success": "You survive it. She says you have 'some knees'.",
            "mild_failure": "She blows the whistle every time you breathe.",
            "failure": "You are left dangling from the pull-down machine while she finishes a story.",
            "critical_failure": "She makes you race the Air Walker until you fall off it into the flower bed.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Bring her a cake",
            "description": "Soften her up.",
            "critical_success": "She is so touched that she cancels training for ever and shares the cake.",
            "success": "Cake and gossip. No exercise at all. Perfect.",
            "mild_success": "She eats the cake and only makes you do one machine.",
            "mild_failure": "She says cake calls for extra laps.",
            "failure": "She has complaints about your cake and shares them with the park.",
            "critical_failure": "She inspects the cake, finds shop packaging and will not speak to you until you have done fifty squats.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take the long way round",
            "description": "Avoid the green machines.",
            "critical_success": "You find a lovely new path, a duck pond and a bench with your name nearly on it.",
            "success": "She never spots you. A pleasant walk.",
            "mild_success": "She spots you but cannot catch you. Probably.",
            "mild_failure": "The long way is very long, and muddy.",
            "failure": "You hear the whistle behind you all the way.",
            "critical_failure": "She takes the short way and is waiting at the other end.",
            "effects": {"stress": "-S", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"intelligence": 1},
        },
    ],
}
