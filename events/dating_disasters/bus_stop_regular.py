# The Seven Forty

EVENT = {
    "id": "date_bus_stop_regular",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2.5,
    "title": "The Seven Forty",
    "description": "For weeks the same person has waited at your bus stop. Today the bus is very late and they've just said hello.",
    "options": [
        {
            "label": "Say hello back properly",
            "description": "With a follow-up sentence.",
            "critical_success": "You miss three buses on purpose. By the fourth you've arranged your first of many evenings out.",
            "success": "You swap names and complaints about the timetable, and you're seeing each other by Friday.",
            "mild_success": "It's mostly about the weather, but the weather lasts, and so do you.",
            "mild_failure": "You answer 'you too' to hello and can't recover.",
            "failure": "The bus arrives halfway through your sentence and they get on.",
            "critical_failure": "You say hello so loudly that they cross to the stop opposite for good.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Offer half your flapjack",
            "description": "Universal language.",
            "critical_success": "They bring a homemade one the next morning, and the morning after. Somewhere in there you became a couple.",
            "success": "They accept, and offer a flask in return. It's a very good arrangement, and soon it's official.",
            "mild_success": "They don't like oats but they like you. You're going out.",
            "mild_failure": "They're allergic to hazelnuts, which you both find out the hard way.",
            "failure": "They say they've just had breakfast, and move a step away.",
            "critical_failure": "A pigeon takes the flapjack straight out of your hand, mid-offer.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Stage a timetable protest",
            "description": "Impress them with how angry you are about buses.",
            "critical_success": "The council adds two buses by lunchtime and is furious about it.",
            "success": "The council promises to look into it, in a very cross letter.",
            "mild_success": "The whole queue signs your petition. All three of them.",
            "mild_failure": "Nobody else at the stop joins in.",
            "failure": "The bus driver thinks you're complaining about him and drives past.",
            "critical_failure": "Your placard blows into the road and you spend the morning chasing it.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "standing": {
                "critical_success": {
                    "council": "-1",
                },
                "success": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Put your headphones in",
            "description": "Not today.",
            "critical_success": "The song is perfect, the bus is empty and you get the front seat.",
            "success": "A calm, private journey.",
            "mild_success": "You nod politely and escape into music.",
            "mild_failure": "The battery dies at the second stop.",
            "failure": "You sing aloud without knowing.",
            "critical_failure": "You walk into the road looking for your bus and get a long, long horn.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
