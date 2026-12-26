# The Cancellation Maze

EVENT = {
    "id": "money_cancellation_maze",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Cancellation Maze",
    "description": (
        "You have been paying for a streaming service called 'Wobbleflix' for fourteen months. You have never once watched it, and you do not know how you signed up.\n\n"
        "To cancel, the website asks you to 'Call, write or present yourself in person at the Wobbleflix Lighthouse'."
    ),
    "options": [
        {
            "label": "Call the number",
            "description": "Brace for the hold music. It is a single flute.",
            "critical_success": "After two hours the flute stops and a real person answers. They cancel everything and refund six months out of pity.",
            "success": "You get through, say the magic words 'cancel please' four times, and the charge stops.",
            "mild_success": "They cancel it, but at the end of the quarter, which is only slightly sooner than never.",
            "mild_failure": "The line drops after an hour and you must start again. The flute plays you out.",
            "failure": "They offer you three months free if you stay. You say no twice, then yes by accident.",
            "critical_failure": "The operator signs you up for a premium plan by mistake and says they cannot undo it until Thursday.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_cancellation_maze",
                                "option": "call_the_number",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You know the drill: 'cancel please', four times, no eye contact. It's over in a minute.",
                    "failure": "'Welcome back,' says the voice, warmly. They remember you, and you say yes by accident.",
                }
            ],
        },
        {
            "label": "Present yourself at the Lighthouse",
            "description": "It is three hours away, and on a cliff.",
            "critical_success": "The keeper is delighted to see you. He cancels everything, serves tea and shows you a view that changes your outlook.",
            "success": "You make it to the Lighthouse, and the keeper cancels the subscription on a very old typewriter. He gives you a mint.",
            "mild_success": "You arrive after closing. A seagull reads you the terms and conditions, which counts.",
            "mild_failure": "You get lost on the way and end up at a different lighthouse. They are kind, but cannot help.",
            "failure": "The Lighthouse is closed for 'the season'. You spend the day eating chips on a cliff.",
            "critical_failure": "You climb all the stairs, only to find a sign reading 'Gone to lunch'. It is dated last March.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "health": "+S", "money": "+XS"},
        },
        {
            "label": "Cancel the card instead",
            "description": "Cut off the money at source.",
            "critical_success": "The bank cancels the card and also catches three other sneaky charges. You save a small fortune and a fair bit of dignity.",
            "success": "The payment stops and Wobbleflix sends three angry emails. You mark them as read in a calm, sweeping way.",
            "mild_success": "The card is cancelled, but a new one is needed. It takes a week to arrive.",
            "mild_failure": "The bank warns of a fee for the new card. You pay it with a heavy sigh.",
            "failure": "Wobbleflix chases you with a debt collector. The collector turns out to be a very polite flute player.",
            "critical_failure": "The card is cancelled but so is your phone bill, and a mildly embarrassing call to the phone company follows.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
        },
        {
            "label": "Just watch the thing",
            "description": "You are paying for it. You might as well see what you get.",
            "critical_success": "It turns out to be a very good show about a lighthouse keeper. You watch the lot in a weekend and feel oddly seen.",
            "success": "You find a cooking show you love. You decide to keep the subscription, with a mild sense of triumph.",
            "mild_success": "It is fine. You watch two episodes of something about badgers and fall asleep, happily.",
            "mild_failure": "Every show is a sequel to something you have not seen. You fall asleep within minutes.",
            "failure": "The only thing on is a documentary about subscriptions. You feel judged, and a bit sick.",
            "critical_failure": "You start a series and cannot stop. It is eleven seasons long and you miss a whole day of real life.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
