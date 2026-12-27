# Volunteer Day on the Little Steam Line

EVENT = {
    "id": "bus_heritage_railway",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Volunteer Day on the Little Steam Line",
    "description": "The Lower Snoddington Steam Railway runs for a mile and a quarter and is defended with great passion. They need a volunteer.\n\nSomeone hands you an oily rag and a whistle.",
    "options": [
        {
            "label": "Stoke the engine",
            "description": "Shovel like you mean it.",
            "critical_success": "You get up such a head of steam that the train goes a mile and a half. There is talk of a statue.",
            "success": "A fine run. Everyone says you've a stoker's shoulders.",
            "mild_success": "The train makes it, slowly, and you ache in new places.",
            "mild_failure": "You put the fire out with enthusiasm.",
            "failure": "Soot, blisters, and the train rolls gently backwards.",
            "critical_failure": "You bend down for a dropped toffee just as the coal chute opens.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-M",
            },
            "deadly": "Buried under a tonne of heritage coal while reaching for a toffee",
        },
        {
            "label": "Blow the whistle",
            "description": "The glamorous job.",
            "critical_success": "Your whistle is so pure that two dogs and a retired stationmaster come to tears.",
            "success": "Crisp, confident and on time. They give you a badge.",
            "mild_success": "A decent peep, a bit early.",
            "mild_failure": "You blow it with the stationmaster's ear in the way.",
            "failure": "You swallow the pea.",
            "critical_failure": "Your whistle sends the train off without its passengers. The committee holds an inquiry.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Run the tea hut",
            "description": "The real engine of the railway.",
            "critical_success": "Your rock cakes become famous. Coaches arrive from three counties, and the tin overflows.",
            "success": "A roaring trade. You're slipped a share of the takings.",
            "mild_success": "You break even and eat the difference.",
            "mild_failure": "You give the wrong change all afternoon, out of your own pocket.",
            "failure": "The urn springs a leak over the souvenir tea towels.",
            "critical_failure": "The hut catches light. The committee takes your deposit and your apron.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+S",
                "money": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
