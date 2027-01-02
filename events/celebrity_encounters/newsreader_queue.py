# The Newsreader in the Queue

EVENT = {
    "id": "celeb_newsreader_queue",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Newsreader in the Queue",
    "description": (
        "In the supermarket queue stands Hilary Voss, the evening newsreader, buying one lemon. She is still talking in her news voice.\n\n'Tonight, the queue moves slowly,' she says to nobody. 'Our reporter at till four says the card machine is broken.' People are starting to answer her."
    ),
    "options": [
        {
            "label": "Play the TV reporter",
            "key": "play_the_live_reporter",
            "description": "Report live from till four.",
            "critical_success": "You report on the lemon so seriously that Hilary ends the queue's 'news show' with a tear and asks you to be a guest on Thursday's real news.",
            "success": "Your live report on a 'problem in the biscuit aisle' goes very well. Hilary shakes your hand and the whole queue claps.",
            "mild_success": "Your reporting is wobbly but sincere. Hilary says 'thank you, over to you' and it feels oddly like an honour.",
            "mild_failure": "You went to the wrong till and ended up reporting on a man's cucumber. Hilary politely moves on.",
            "failure": "You freeze mid-sentence and say 'and back to the studio'. There is no studio. Hilary wipes the silence away with a cough.",
            "critical_failure": "You announce a lemon shortage across the nation. Three people start panic-buying citrus and security asks you to leave.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "celeb_wrong_award_winner", "option": "give_a_tearful_speech"}
                        ]
                    },
                    "success": "You report as calmly as someone who has been on stage at the Glitterbowl Awards. Hilary shakes your hand and the queue claps.",
                    "failure": "You freeze, then thank your dentist and 'the lighthouse itself' out of habit. Hilary coughs to fill the silence.",
                },
            ],
        },
        {
            "label": "Ask her for the weather",
            "description": "Sooner or later, they all do it.",
            "critical_success": "Hilary delivers a full forecast just for you, with a sunny spell timed for your weekend. It is, annoyingly, right.",
            "success": "She gives you a clear weather report and draws the weather lines in the air. Your whole day feels better planned.",
            "mild_success": "She says 'rain later, I'm told' and looks quietly pleased to have been asked something normal.",
            "mild_failure": "She says that's a different department, and you feel as though you've asked the vicar for a pizza.",
            "failure": "Hilary tells you, in the news voice, that you are 'a person who asks about weather' and the queue looks at you.",
            "critical_failure": "She announces your request to the whole supermarket as a breaking story. By the tills you are a minor headline.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Mind your own basket",
            "description": "Just buy the biscuits.",
            "critical_success": "You are so unbothered that Hilary, rattled, asks how you stay so calm. You share a lovely chat about biscuits.",
            "success": "You get through the tills quickly and enjoy a smug, peaceful walk home.",
            "mild_success": "You get your shopping done, though the news voice follows you to the car park.",
            "mild_failure": "You can't stop listening and put the milk back on the wrong shelf. It is somehow in tonight's bulletin.",
            "failure": "You drop the eggs while trying not to listen. Hilary reports on it in a sombre tone.",
            "critical_failure": "You flee with an unpaid-for lemon. Hilary reads out the full theft live from the doorway.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Correct her grammar",
            "description": "Should the queue be 'less' or 'fewer' long?",
            "critical_success": "She is delighted. Nobody has corrected her in years. She hugs you and gives you the lemon.",
            "success": "She pauses, grins and thanks you. She admits you are the first person to catch it in a decade.",
            "mild_success": "She takes the note graciously, and clearly adds it to a long list of notes.",
            "mild_failure": "You were wrong. It was correct all along. The queue goes quiet.",
            "failure": "She stares at you for a full ten seconds, in a news voice, and says, 'We'll be right back.'",
            "critical_failure": "She quotes your correction on tomorrow's bulletin, naming you 'a member of the public with opinions'.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Answer her in your Youth Takeover voice",
            "description": "You have done the news.",
            "critical_success": "Hilary remembers that broadcast. She hands you her lemon and the rest of the bulletin, and the queue rises to its feet.",
            "success": "Your deepest voice meets hers. She calls you 'a colleague' and you glow all the way home.",
            "mild_success": "A decent bulletin about bin bags, with one squeak.",
            "mild_failure": "You reach the word 'allotment' and you remember everything from last time.",
            "failure": "You giggle at your own headline and the queue reports on that instead.",
            "critical_failure": "You announce a lemon shortage. There is panic in the fruit aisle.",
            "conditions": {
                "happened": [
                    {"event": "radio_school_takeover", "option": "read_the_news", "outcome": "win"}
                ]
            },
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
