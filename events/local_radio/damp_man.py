# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_guest_slot [local_radio/guest_slot.py]: host_a_late_night_advice_hour on mild success (in 3 to 9 days)
# --- End of story links ---

# The Damp Tip

EVENT = {
    "id": "radio_damp_man",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "About That Tip on Damp",
    "description": "A man is waiting outside Puddle FM with a bucket, looking very unhappy. On your late-night advice hour you told him what to do about his damp. He did it.",
    "followup_only": True,
    "after": {
        "event": "radio_guest_slot",
        "option": "host_a_late_night_advice_hour",
        "outcome": "mild_success",
        "in_days": [3, 9],
    },
    "options": [
        {
            "label": "Own up on air",
            "conduct": "honest",
            "description": "Honesty, at midnight.",
            "critical_success": "Your apology is so lovely that the man cries, forgives you and brings cake every Thursday.",
            "success": "He is satisfied, and listeners ring in to say how refreshing it is.",
            "mild_success": "He accepts, but would like it repeated at a more sociable hour.",
            "mild_failure": "Three more callers come forward with their own damp.",
            "failure": "Your apology contains a second tip, and he writes it down.",
            "critical_failure": "He brings the wet wall into the studio. Some of it, anyway.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Go round and look at the wall",
            "description": "Put it right yourself.",
            "critical_success": "You find the leak, fix it and discover an old tin of coins behind the skirting. He insists you have it.",
            "success": "A dry wall and a grateful man. You have a cup of tea in his driest room.",
            "mild_success": "It's less damp. He calls it 'moist' and lets you go.",
            "mild_failure": "You agree with him that it's damp.",
            "failure": "Your foot goes through the plaster, and that is now your bill.",
            "critical_failure": "Then the ceiling starts to go too.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": -200},
        },
        {
            "label": "Tell him to give it time",
            "description": "Advice is a slow medicine.",
            "critical_success": "He gives it time, the weather turns, and the wall dries. You are a genius.",
            "success": "He agrees that these things can't be rushed and goes home.",
            "mild_success": "He goes, though he leaves the bucket.",
            "mild_failure": "He says he'll give it until Thursday.",
            "failure": "He gives it time on your doorstep.",
            "critical_failure": "He rings every show from then on with a damp report.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
