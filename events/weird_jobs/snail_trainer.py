# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_thunderbolt_retires [weird_jobs/thunderbolt_retires.py]: any option on a win (in 8 to 18 days)
# --- End of story links ---

# Racing Snail Trainer

EVENT = {
    "id": "job_snail_trainer",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Racing Snail Trainer",
    "description": (
        "You've answered an advert to train a racing snail called Thunderbolt for the "
        "Grand Garden Derby. The owner, a retired colonel, says Thunderbolt 'has the heart "
        "of a champion and the legs of a snail'. He has no legs. He's a snail.\n\n"
        "The race is in a week. The current record is ninety centimetres in an hour."
    ),
    "options": [
        {
            "label": "Train him very hard",
            "key": "a_strict_training_montage",
            "description": "Lettuce sprints. Hill climbs. Motivational shouting.",
            "critical_success": "Thunderbolt smashes the world record by three centimetres. The colonel faints with joy. You're carried around the lawn.",
            "success": "Thunderbolt wins the Derby by a whole shell. The colonel pays you a bonus and gives you his old medal.",
            "mild_success": "Thunderbolt comes second to a slug who was not technically eligible. The colonel lodges an appeal.",
            "mild_failure": "Thunderbolt is overtrained. He goes into his shell on the start line and refuses to come out until Tuesday.",
            "failure": "Thunderbolt goes the wrong way and finishes a slow lap of the colonel's patio. The crowd boos gently.",
            "critical_failure": "Thunderbolt is eaten by a thrush in front of three hundred spectators. The colonel needs a sit-down.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Believe in him",
            "description": "Pep talks. Lots of pep talks.",
            "critical_success": "Thunderbolt is so moved by your speech he moves faster than any snail in history. A tear runs down the colonel's moustache.",
            "success": "Thunderbolt clearly feels loved. He races his heart out and wins by a nose, or what snails have instead.",
            "mild_success": "Thunderbolt finishes a respectable fourth. You're both very proud.",
            "mild_failure": "Thunderbolt listens to every word, then goes to sleep under a leaf.",
            "failure": "Your speech is so emotional that you cry, which makes the course salty. Thunderbolt refuses to cross it.",
            "critical_failure": "Thunderbolt falls in love with the snail in lane four. They run away together behind the shed.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Give him a tiny turbo shell",
            "description": "It's not cheating. It's engineering.",
            "critical_success": "Thunderbolt rockets across the finish line in four seconds. The judges, baffled, allow it. You're both legends.",
            "success": "Thunderbolt wins by a mile. The judges are suspicious but can't find the rule against tiny rockets.",
            "mild_success": "The turbo works for a bit, then sputters. Thunderbolt still wins, smoking slightly.",
            "mild_failure": "The judges spot the turbo shell. Thunderbolt is disqualified and you're banned from the garden.",
            "failure": "The turbo fires backwards. Thunderbolt shoots into the hedge and the colonel's prize marrow is ruined.",
            "critical_failure": "Thunderbolt goes into space. The space agency sends a very cross letter.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
        },
    ],
}
