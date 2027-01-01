# Something Went Ping
# Gym regulars (the "gym_regular" flag from /activity) risk this one.

EVENT = {
    "id": "fitness_gym_injury",
    "conditions": {"flags": ["gym_regular"]},
    "weight": 1.5,
    "title": "Something Went Ping",
    "description": (
        'Halfway through a heavy set, something in your back goes "ping". '
        "It's not a nice ping. It's the ping of a body filing a complaint.\n\n"
        "The gym goes quiet. Somebody offers you a foam roller, like a sword."
    ),
    # The gym habit is broken for now, unless training through it works.
    "options": [
        {
            "label": "Rest it properly",
            "description": "Sofa, hot water bottle, a lot of television.",
            "critical_success": "You rest like a professional athlete. A week later you're back to normal and you've finished three box sets.",
            "success": "A few quiet days on the sofa and the ping fades. Your back forgives you, mostly.",
            "mild_success": "It heals slowly. You walk like a cowboy for a week, but it heals.",
            "mild_failure": "You rest, but you keep forgetting and reaching for the top shelf. Every time, ping.",
            "failure": "You sneeze, and the ping comes back with a friend. Another week on the sofa.",
            "critical_failure": "You fall asleep on the sofa in a terrible position and wake up with a ping in your neck too. You now turn your whole body to look at things.",
            "checks": {"health": 1},
            "effects": {"health": "-S", "fitness": "-S", "stress": "-S"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["-inj_any", "-gym_regular"]},
            "failure_sets": {"flags": ["-gym_regular"]},
        },
        {
            "label": "Train through the pain",
            "description": "Pain is just weakness leaving the body. Probably.",
            "critical_success": "Against all advice, it works: the ping pops back into place and you lift your best ever. Your physio would be furious.",
            "success": "You grit your teeth and carry on. By the end of the week the ping has given up and gone.",
            "mild_success": "You train gently and it slowly settles, though you groan every time you sit down.",
            "mild_failure": "You push on and the ping becomes a twang. You limp home holding your back like an old car door.",
            "failure": "The ping becomes a pop, and the pop becomes a week in bed. Lesson learned, the hard way.",
            "critical_failure": "You try one more rep and your back seizes up completely. Two staff members carry you to the car park like a plank.",
            "critical_failure_effects": {"health": -35},
            "checks": {"fitness": 1, "health": 1},
            "effects": {"health": "-S", "fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-L", "fitness": "-M"},
            "failure_sets": {"flags": ["-gym_regular"]},
        },
        {
            "label": "See a physio",
            "description": "Expensive, but they know where the ping lives.",
            "critical_success": "The physio finds the knot in seconds, fixes it with one terrifying click and gives you exercises that make you feel better than before.",
            "success": "A few sessions of being prodded firmly and you're good as new, with a sheet of stretches you'll definitely do.",
            "mild_success": "The physio helps, though most sessions are spent hearing about their holiday in Malta. Your back is better; your knowledge of Malta, unmatched.",
            "mild_failure": "The physio's stretches make you feel better, then worse, then confusingly taller. The ping remains.",
            "failure": "You get the only physio who seems scared of backs. They mostly pat it. It doesn't help.",
            "critical_failure": "The physio's table collapses with you on it. You leave with your old ping, a new, worse one and a bill for the table.",
            "critical_failure_effects": {"health": -25},
            "money_lost": {"critical_failure": -70},
            "checks": {"health": 1},
            "effects": {"money": "-M", "health": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["-inj_any", "-gym_regular"]},
            "failure_sets": {"flags": ["-gym_regular"]},
        },
    ],
}
