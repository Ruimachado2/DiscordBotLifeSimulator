# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_ironing_mountain [home_life/ironing_mountain.py]: put_it_off_for_another_week on a win (in 2 to 8 days)
# May book:
#   then_home_ironing_mountain [home_life/then_home_ironing_mountain.py]: wear_the_creases_with_pride on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_ironing_mountain, when "put_it_off_for_another_week" went well.

EVENT = {
    "id": "after_home_ironing_mountain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_ironing_mountain",
        "option": "put_it_off_for_another_week",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Mountain Is Still There",
    "description": "You had a rather nice evening instead of doing the ironing. The mountain has waited patiently, and now you've had **an invitation that calls for something smart**.",
    "options": [
        {
            "label": "Dig into the pile",
            "key": "mine_the_mountain",
            "description": "There's something good in there.",
            "critical_success": "You find a splendid outfit, barely creased, with a banknote in the pocket.",
            "success": "You pull out something that will do very nicely.",
            "mild_success": "You find something smart from the waist up.",
            "mild_failure": "You start a small avalanche.",
            "failure": "The only smart thing in there is a tea towel.",
            "critical_failure": "You vanish inside and miss the whole occasion.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Wear the creases with pride",
            "description": "Call it a look.",
            "critical_success": "Three people ask where you got it. You've started a fashion.",
            "success": "Nobody minds and you have a lovely time.",
            "mild_success": "You get one comment, kindly meant.",
            "mild_failure": "Someone offers to take your coat and then decides not to.",
            "failure": "Someone asks if you slept in it, on a bus full of people.",
            "critical_failure": "You're mistaken for the dust sheet and have a drink put on you.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Stay in again",
            "description": "It worked last time.",
            "critical_success": "It's the finest evening in of your life and the occasion turns out to be a dreadful bore.",
            "success": "A cosy night. No regrets.",
            "mild_success": "A nice night, with a small twinge.",
            "mild_failure": "Photos arrive all evening of everyone having fun.",
            "failure": "They turn up at your door to fetch you, mountain and all.",
            "critical_failure": "You are never invited again, and the mountain stays where it is, very happy.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
