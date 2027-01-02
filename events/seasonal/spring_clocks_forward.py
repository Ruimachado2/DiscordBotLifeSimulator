# The Lost Hour

EVENT = {
    "id": "season_spring_clocks_forward",
    "season": "spring",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Lost Hour",
    "description": (
        "The clocks go forward in spring, and yours have each picked their own night for it. You have one that did it by itself, "
        "one that did not, and one that now says a time it has clearly made up.\n\n"
        "Nobody agrees what time it is. Next door's cat is already demanding breakfast."
    ),
    "options": [
        {
            "label": "Fix every clock properly",
            "description": "A thorough tour with a chair and a screwdriver.",
            "critical_success": "Every clock agrees, ticks in sync and the oven even beeps cheerfully about it. You feel in perfect control of time itself.",
            "success": "After twenty minutes on the chair every clock is right. You are very smug about it.",
            "mild_success": "All fixed apart from the oven, which stays an hour behind. You decide it lives in its own time zone.",
            "mild_failure": "You fix the clocks, then notice you've moved the wrong ones. You fix them again, with a sigh.",
            "failure": "You get so stuck on the wall clock that you lose the better part of the morning.",
            "critical_failure": "You fall off the chair, bang your shin and break the wall clock, which stops at exactly the wrong time.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "invent_ten_minute_time_machine"}]},
                    "success": "You've dealt with worse than one hour. After a fridge full of yous, this is restful.",
                    "failure": "You try explaining the lost hour the way you'd explain a time machine. By lunchtime you've confused even yourself.",
                }
            ],
        },
        {
            "label": "Ignore it and stay on old time",
            "description": "Time is just something people made up.",
            "critical_success": "You live an hour behind all day and it turns out wonderful. Everyone you meet is also late and wants to hear about your method.",
            "success": "You take it easy all day on old time. You miss one thing, but it was probably optional.",
            "mild_success": "You're late for most things, but you have a good excuse and a nice lie-in.",
            "mild_failure": "You turn up an hour late to everything and the world is quietly cross about it.",
            "failure": "You miss a meeting, a bus and a delivery, in that order, and spend the afternoon apologising.",
            "critical_failure": "You show up an hour late to a big appointment and they've already given your slot to someone called Dave.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Make the most of the extra light",
            "description": "Evenings are longer. Go out in them.",
            "critical_success": "You go for a walk in golden light and stumble on a lovely hidden garden. You make friends with a man called Brian and his rhubarb.",
            "success": "A long bright evening walk clears your head. Birds sing. You feel properly alive.",
            "mild_success": "It's a pleasant evening, though a bit chilly. You wear a coat and feel fine.",
            "mild_failure": "The light is lovely, but you've forgotten how dark the mornings are now and you walk into a bin.",
            "failure": "You stay out too long, catch a cold and find out that spring isn't warm yet.",
            "critical_failure": "You walk into a puddle, then a hedge, then a very confident goose. The goose wins.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Go back to bed",
            "description": "The lost hour can be found in the duvet.",
            "critical_success": "You sleep deeply and wake perfectly rested, with the strange feeling that you've cheated time and won.",
            "success": "A lovely lie-in. You wake up refreshed and slightly confused about what day it is, which is fine.",
            "mild_success": "You doze on and off until noon. It's nice, but also a bit guilty.",
            "mild_failure": "You can't actually sleep, so you lie there worrying about the lost hour instead.",
            "failure": "You sleep too long and wake up grumpy and heavy, with a crease on your face.",
            "critical_failure": "You wake up at dusk, in total confusion, with a headache and a very hungry cat at the window.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
