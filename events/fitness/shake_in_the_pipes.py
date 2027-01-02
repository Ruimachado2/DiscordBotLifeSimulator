# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_sentient_shake [fitness/sentient_shake.py]: pour_it_down_the_sink on a loss (in 5 to 14 days)
# --- End of story links ---

EVENT = {
    "id": "fitness_shake_in_the_pipes",
    "title": "Something Lifting in the Pipes",
    "description": "Every night at three the radiators clank in sets of ten. This morning the bathroom plughole said 'ONE MORE REP' (one more lift). The protein shake you poured away has been living in the pipe under the sink, and it has been training.",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "fitness_sentient_shake",
        "option": "pour_it_down_the_sink",
        "in_days": [5, 14],
        "outcome": "loss",
    },
    "options": [
        {
            "label": "Do the workout with it",
            "description": "It's up at three anyway. So are you.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+L", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "critical_failure": "It counts backwards, on purpose. You are still squatting at midnight.",
            "failure": "You pull something trying to keep up with a sink.",
            "mild_failure": "It insists on leg day and the pipes knock until you give in.",
            "mild_success": "A hard session in the bathroom. It says you've 'got something, maybe'.",
            "success": "Ten sets to the sound of clanking pipes. You've never been so motivated by plumbing.",
            "critical_success": "It says 'proud of you, champ', burps once and moves on down the drain to inspire the street.",
        },
        {
            "label": "Call a plumber",
            "description": "Somebody has to have a word with that pipe.",
            "effects": {"stress": "-M"},
            "failure_effects": {"money": "-S", "stress": "+XS"},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "critical_failure": "The plumber comes out of your bathroom enormous and hands in his notice.",
            "failure": "He drinks a bit for a dare, shouts for an hour and still charges you.",
            "mild_failure": "He says it's 'just air in the pipes' while the pipes shout 'AIR IS WEAKNESS'.",
            "mild_success": "He flushes it through. You hear faint counting from next door.",
            "success": "One long flush and silence. You've never enjoyed a quiet radiator so much.",
            "critical_success": "The plumber takes it home in a bucket as a training partner. Everyone's happy.",
        },
        {
            "label": "Feed it celery down the plughole",
            "description": "Take away its protein. Try to weaken it with vegetables.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "Celery makes it lean and furious. It gets into the shower head.",
            "failure": "It spits the celery back up at the ceiling.",
            "mild_failure": "It eats the celery and asks what else you've got.",
            "mild_success": "It grumbles about losing muscle and quietens down, mostly.",
            "success": "A week of celery and it's far too tired to lift anything. Peace.",
            "critical_success": "It takes up gentle stretching instead. The pipes now hum softly at bedtime.",
        },
    ],
}
