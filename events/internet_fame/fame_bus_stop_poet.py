# The Bus Stop Poet

EVENT = {
    "id": "fame_bus_stop_poet",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Bus Stop Poet",
    "description": (
        "Someone has filmed you at the bus stop muttering a rhyme about "
        "the number 14 being late. It was meant only for you and an old "
        "lady. It now has a million views and a very sincere comments "
        "section.\n\n"
        "A stranger calls you 'the voice of public transport'."
    ),
    "options": [
        {
            "label": "Write a follow-up poem",
            "description": "Give the people what they want.",
            "critical_success": "Your new poem about delayed trains is called a classic. A local theatre asks you to perform, and pays you and gives you a good seat.",
            "success": "Your second poem gets even more views and you gain a handful of fans. A bus driver sends a polite thank-you.",
            "mild_success": "The second poem is a little weaker, but fans are loyal and you get kind notes.",
            "mild_failure": "Your second poem rhymes 'orange' with 'door-hinge' and the comments are brutal but affectionate.",
            "failure": "The follow-up is about a different bus stop and the internet feels betrayed.",
            "critical_failure": "The follow-up accidentally insults a bus company, which responds with a 40-line rhyming statement and a lawyer.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "college_night_radio_slot", "option": "read_your_own_poetry"}
                        ]
                    },
                    "success": "You've had practice, at 3 a.m. on student radio. The second poem is better, and a night porter called Dennis is first to share it.",
                    "failure": "You dust off a poem from your radio days. The internet, unlike Dennis, is not asleep enough to enjoy it.",
                },
            ],
        },
        {
            "label": "Give a quiet interview to a local paper",
            "description": "Calm and short.",
            "critical_success": "The paper puts you on page three, next to the weather, and a photo of you at the stop. People wave to you for a week.",
            "success": "The article is kind and short, and you get recognised in the baker's. A free bun appears.",
            "mild_success": "They misspell your name but the article is nice enough. A neighbour cuts it out for you, and for the bus stop.",
            "mild_failure": "The reporter keeps asking about the buses and you have no strong feelings. It makes a dull article.",
            "failure": "They print a quote you did not say. It's a better quote than anything you did say, which is worse.",
            "critical_failure": "The paper prints the wrong photo, of someone with a very different face and a parrot, and says that person wrote your poem.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Avoid the bus stop for a while",
            "description": "Take a few different routes.",
            "critical_success": "You discover a lovely route to work through a park and a bakery. You are calmer, fitter and totally forgotten by next week.",
            "success": "You walk, get some air and avoid being recognised. The fuss dies down and you are fitter.",
            "mild_success": "You avoid the stop, though a few fans spot you in the high street. It's quiet enough.",
            "mild_failure": "The new route is longer and rainier. You miss the bus anyway and get recognised by a pigeon.",
            "failure": "You get lost on the new route and end up at a bus stop you have never seen, where a tiny crowd chants your poem.",
            "critical_failure": "Your absence is noted online and a hashtag asks #WhereIsTheBusPoet. You are accidentally in the news again.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You discover a lovely route through a park and a bakery. You are calmer, fitter and totally forgotten by next week.",
                }
            ],
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
        },
        {
            "label": "Sell mugs with the poem on",
            "description": "Do it while people still care.",
            "critical_success": "The mugs sell out in an afternoon and the bus company orders a hundred for staff. You make real money and your name is on a mug.",
            "success": "A few dozen mugs sell and you earn a modest profit. People say 'it's the poet' when you pass.",
            "mild_success": "The mugs sell steadily to friends and family. It's a small, warm business.",
            "mild_failure": "The mugs arrive with a typo that says 'the 41 is late'. Nobody cares about the 41.",
            "failure": "The printer misreads the poem and prints a different one, much ruder, on every mug.",
            "critical_failure": "The mugs arrive in tiny sizes, the sort for a doll's house, and you have 200 of them and a debt.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "+S"},
        },
    ],
}
