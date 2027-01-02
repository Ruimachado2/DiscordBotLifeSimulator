# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_half_marathon [fitness/after_fitness_half_marathon.py]: run_the_half on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Half Marathon
# For anyone who has run the charity 10K.

EVENT = {
    "id": "fitness_half_marathon",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "conditions": {"experiences": ["ran_a_10k"]},
    "weight": 2,
    "title": "Your Name Is on a List",
    "description": "You ran the charity 10K, and the organisers have not forgotten. A number has arrived in the post for the Little Grumbling Half Marathon.\n\nYou didn't enter. Somebody was very proud of you and entered you.",
    "options": [
        {
            "label": "Run the half",
            "description": "Twice as far, one banana.",
            "critical_success": "You finish strong, pass a man dressed as a carrot, who takes it badly, and feel ten feet tall.",
            "success": "A long, steady, glorious run. The medal is slightly less cheap than the last one.",
            "mild_success": "You walk the last two miles, medal and dignity mostly intact.",
            "mild_failure": "Your knees start to complain badly at mile nine.",
            "failure": "You stop for a sit down and wake up as the stalls are being packed away.",
            "critical_failure": "You take the wrong turn at the gasworks and finish in the next town.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+L"},
            "difficulty": "hard",
            "failure_effects": {"health": -20},
        },
        {
            "label": "Run it in the banana suit",
            "description": "If you must, do it with style.",
            "critical_success": "The crowd carries you the last hundred metres. A sculptor asks you to pose.",
            "success": "Slow, warm and enormously popular.",
            "mild_success": "You finish, a bit cooked, to kind applause.",
            "mild_failure": "The suit chafes in ways you will not describe.",
            "failure": "A seagull takes an interest around mile four and keeps it.",
            "critical_failure": "You faint from banana heat and are fanned awake by a radish.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Hand in your number",
            "description": "One 10K was plenty.",
            "critical_success": "You give it to a nervous first-timer, who wins their age group and thanks you in the paper.",
            "success": "Returned, no fuss, and you watch from a deckchair.",
            "mild_success": "They give you a T-shirt anyway, and you feel a fraud in it.",
            "mild_failure": "You're asked to marshal instead, in the drizzle.",
            "failure": "Whoever entered you takes it very personally.",
            "critical_failure": "Your race number is lost, so all afternoon the organisers think you are missing somewhere on the route.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
