# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_half_marathon [fitness/fitness_half_marathon_letter.py]: run_the_half on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_half_marathon, when "run_the_half" went well.

EVENT = {
    "id": "after_fitness_half_marathon",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_half_marathon",
        "option": "run_the_half",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"experiences": ["ran_a_10k"]},
    "title": "They've Entered You Again",
    "description": "You got round the **half marathon**, and somebody was watching with pride. A new envelope has arrived. You've been put down for the Little Grumbling Stair Climb: all the way up the church tower, against the clock.",
    "options": [
        {
            "label": "Climb it",
            "description": "One step, then the next three hundred.",
            "critical_success": "You reach the top in record time and ring the bell. The prize is a purse and your name on a plaque.",
            "success": "A strong climb and a magnificent view.",
            "mild_success": "You make it, on all fours for the last flight.",
            "mild_failure": "You get as far as the door to the bells and your legs give up.",
            "failure": "You climb the wrong stairs and end up in the vicar's changing room.",
            "critical_failure": "You get wedged at the narrow bit and are rescued with butter.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Time the others",
            "description": "A stopwatch is very light.",
            "critical_success": "Your timing is so exact that they make you official, with a fee.",
            "success": "A cheerful day, clicking and cheering.",
            "mild_success": "You miss a couple of finishers, who guess their own.",
            "mild_failure": "You forget to press start.",
            "failure": "You time the vicar at minus four minutes.",
            "critical_failure": "You drop the watch down the tower and it's an antique.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Find out who keeps entering you",
            "description": "It's time for a word.",
            "critical_success": "You find them, they're thrilled, and you end up with a proper training friend and lunch on them.",
            "success": "You find them and agree they'll ask first.",
            "mild_success": "They promise, but you're not sure they mean it.",
            "mild_failure": "Nobody owns up.",
            "failure": "You accuse the wrong person, who is very offended.",
            "critical_failure": "They've already entered you in four more.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
    ],
}
