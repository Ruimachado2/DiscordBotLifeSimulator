# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_moving_day [friends/moving_day.py]: pivot on a loss (in 2 to 8 days)
# May book:
#   then_friend_moving_day [friends/then_friend_moving_day.py]: measure_it_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_moving_day, when "pivot" went badly.

EVENT = {
    "id": "after_friend_moving_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_moving_day",
        "option": "pivot",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Matching Armchair",
    "description": "That twisting and turning on your friend's stairs did not end well for anybody. Now your friend has rung about **the matching armchair**, which is still at the bottom, and says you owe it another try.",
    "options": [
        {
            "label": "Measure it first",
            "description": "A tape measure and a plan.",
            "critical_success": "Your sums are perfect. The armchair glides up all four floors and your reputation is restored.",
            "success": "It fits with only a finger of space to spare. You try not to look surprised.",
            "mild_success": "The measurements are nearly right. You lose some paint and gain an armchair on the fourth floor.",
            "mild_failure": "You measured the chair and forgot the door. It waits on the landing.",
            "failure": "You measured in two different units. The chair is wedged and so is your pride.",
            "critical_failure": "The chair jams so firmly that the neighbours have to climb over it to get to bed.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Carry it on your head",
            "description": "Pure strength, with a hat.",
            "critical_success": "You stride up four floors without stopping. Somebody on the second floor applauds.",
            "success": "Up it goes. Your neck will be fine.",
            "mild_success": "You make it in three rests and one small sit-down in the chair.",
            "mild_failure": "You get to the third floor and can't remember which way is forward.",
            "failure": "Your knees give up halfway. You and the chair slide back down together.",
            "critical_failure": "The chair wins on the second landing. It rides you down all the flights and settles on top of you at the bottom, very comfortably.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "deadly": "Carried an armchair downstairs on their head",
        },
        {
            "label": "Send your apologies",
            "description": "Some second tries are best not tried.",
            "critical_success": "Your mate understands completely, and the pizza arrives at your door anyway.",
            "success": "Your mate finds someone with a van, and you have a peaceful afternoon.",
            "mild_success": "Your mate accepts it, with a small sigh down the phone.",
            "mild_failure": "Your mate sends photos of the struggle every ten minutes.",
            "failure": "Your mate tells the whole group that you fear armchairs.",
            "critical_failure": "Your mate brings the armchair round to your door and leaves it there for you to think about.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
