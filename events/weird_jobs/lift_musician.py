# The Lift Musician

EVENT = {
    "id": "job_lift_musician",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Lift Musician",
    "description": "Your job is to play live music in a lift for a department store. You have a stool, a small keyboard and a lanyard that says 'Floor Entertainment'. The lift goes up to the sixth floor and down again. Forty times a day.\n\nA man in a suit is looking at you as if you are a faulty light.",
    "options": [
        {
            "label": "Play the smoothest jazz you can",
            "description": "Give the lift some class.",
            "critical_success": "The lift becomes the best bit of the shop. Shoppers ride up and down for fun, and the manager gives you a raise.",
            "success": "You play a dreamy number and people leave the lift looking soothed.",
            "mild_success": "A few shoppers nod their heads. One sways.",
            "mild_failure": "You play so smoothly nobody notices you at all.",
            "failure": "The keyboard picks up a radio signal halfway through the chorus.",
            "critical_failure": "The lift stops between floors for twenty minutes during your solo. You are asked to play something shorter.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Match the music to the floor",
            "description": "Lingerie gets a love song. Hardware gets a march.",
            "critical_success": "Your floor-by-floor soundtrack is a hit. The store runs an advert about it and every floor gets a theme.",
            "success": "The music fits each floor well. Even the men in hardware tap their feet.",
            "mild_success": "Most of the floors work. Furniture gets a sea shanty by mistake.",
            "mild_failure": "You play a funeral march in children's toys. Parents are worried.",
            "failure": "A man in lingerie asks why you are playing a battle hymn.",
            "critical_failure": "You swap two floors and play a lullaby in the sports department. A man falls asleep on a treadmill.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS", "intelligence": "+XS"},
        },
        {
            "label": "Take requests from passengers",
            "description": "Give the people what they want.",
            "critical_success": "A child requests the most obscure song in the world, and you play it perfectly. The lift gives a standing ovation.",
            "success": "You play a lot of well-known hits. A small singalong breaks out between floors two and four.",
            "mild_success": "You play a couple of songs. The rest are ones you do not know, and you hum.",
            "mild_failure": "Somebody requests the same song six times in a row. It was a one-minute lift.",
            "failure": "A man asks for 'something that is not a song' and you cannot help.",
            "critical_failure": "Someone asks for a song so sad that a whole lift of strangers cry, and nobody is enjoying themselves any more.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "bus_bandstand_tuba", "outcome": "win"}],
                        "not_happened": [
                            {"event": "bus_bandstand_tuba", "option": "turn_the_pages_instead"}
                        ],
                    },
                    "success": "Somebody heard you at the bandstand and asks for an oom-pah. A small singalong breaks out between floors two and four.",
                    "failure": "A man asks for the tuba. You have a small keyboard.",
                },
            ],
        },
        {
            "label": "Play only one note, loudly",
            "description": "A bold artistic statement.",
            "critical_success": "The note becomes a local landmark. A newspaper calls it 'brave' and you get a day off.",
            "success": "You hold the note for the whole ride and it feels strangely right.",
            "mild_success": "People think the lift is broken, and give you a sympathetic nod.",
            "mild_failure": "The man in the suit asks you to play any other note.",
            "failure": "A shopper puts her hands over her ears and gives you a long, silent stare.",
            "critical_failure": "The note shakes a mirror loose on the fourth floor. You are told to take the afternoon off, and then the rest of the week.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S", "money": "-XS"},
        },
    ],
}
