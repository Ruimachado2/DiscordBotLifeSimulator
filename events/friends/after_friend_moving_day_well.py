# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_moving_day [friends/moving_day.py]: pivot on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_moving_day, when "pivot" went well.

EVENT = {
    "id": "after_friend_moving_day_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_moving_day",
        "option": "pivot",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Pivot Consultant",
    "description": "Your famous pivot with the sofa has not been forgotten. A complete stranger is on your doorstep, sweating, to say there's **a piano wedged on a stairwell** and they were told to ask for you.",
    "options": [
        {
            "label": "Take the job",
            "description": "Roll up your sleeves and study the angles.",
            "critical_success": "One word, one turn, and the piano glides free playing a chord. They pay you like a surgeon.",
            "success": "You get it out and earn a good fee.",
            "mild_success": "It moves, minus a leg. They pay a bit.",
            "mild_failure": "It doesn't budge and you've wasted the afternoon.",
            "failure": "You trap your own foot.",
            "critical_failure": "The piano goes down all the flights at once, and they want a contribution.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Advise from a chair",
            "description": "Point, hum and say 'pivot' wisely.",
            "critical_success": "Your calm guidance is so good that they do it in seconds and bring you a tray of tea and biscuits.",
            "success": "Your advice works. Effortless.",
            "mild_success": "It works after they ignore half of it.",
            "mild_failure": "They'd hoped you might lift.",
            "failure": "Your left turns out to be their right.",
            "critical_failure": "The piano goes through the wall on your say-so.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Admit it was luck",
            "description": "Tell them there is no secret.",
            "critical_success": "They're so taken with your honesty that you all free it together and order pizza.",
            "success": "They thank you and call someone with ropes.",
            "mild_success": "They look a bit crushed.",
            "mild_failure": "They don't believe you and camp on the step.",
            "failure": "They tell everyone the Pivot has lost the gift.",
            "critical_failure": "They insist, you try, and you put your back out.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "conduct": "honest",
        },
    ],
}
