# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   depression_biscuit_returns [depression/depression_biscuit_returns.py]: take_biscuit_to_the_park, sit_in_the_garden_with_biscuit on a win (in 8 to 20 days)
# --- End of story links ---

# The Dog Next Door

EVENT = {
    "id": "depression_dog_next_door",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Dog Next Door",
    "description": (
        "The man next door's knee is hurting again, and his dog, a scruffy terrier called Biscuit, hasn't had a proper walk in days. He asks if you'd mind. Biscuit is already holding the lead in his mouth.\n\nBiscuit's tail is going like a windscreen wiper."
    ),
    "options": [
        {
            "label": "Take Biscuit to the park",
            "description": "A proper walk. Ball and everything.",
            "critical_success": "Biscuit finds the best stick in the park, makes friends with every dog there, and introduces you to their owners. You come home muddy, smiling, and asked to walk him every Sunday.",
            "success": "An hour in the fresh air with a dog who thinks you're the best thing ever. It's hard to stay sad around Biscuit.",
            "mild_success": "Just round the park and back, but Biscuit is delighted, and the cold air clears your head a bit.",
            "mild_failure": "Biscuit pulls the whole way and you're worn out by the gate. You head back early, tired.",
            "failure": "It's too much today. You do the walk, but it feels like walking through thick mud.",
            "critical_failure": "Biscuit spots a squirrel and you spot the duck pond, from the inside. You walk home dripping, and Biscuit has never been happier.",
            "checks": {"health": 1},
            "effects": {"fitness": "+S", "happiness": "+M", "stress": "-S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_dog_lawyer", "option": "let_biscuit_lead_the_case"}
                        ]
                    },
                    "success": "He looks just like the Biscuit who once defended you at the kitchen table. An hour with him, and it's hard to stay sad.",
                    "mild_success": "You keep expecting him to produce a tiny tie. It's nearly enough to make you smile.",
                    "failure": "He has your old lawyer's eyes, and today even that is heavy. It feels like walking through thick mud.",
                }
            ],
        },
        {
            "label": "Sit in the garden with Biscuit",
            "description": "A walk is a lot. A sit is fine.",
            "critical_success": "Biscuit curls up on your feet in the sunshine and falls asleep snoring. You don't move for an hour and it's the most peaceful you've felt in ages.",
            "success": "You sit on the step, Biscuit leans against you, and neither of you needs to say anything.",
            "mild_success": "Biscuit would rather be walking, and tells you so, but settles for a tummy rub.",
            "mild_failure": "Biscuit gets bored and digs up next door's begonias. You spend the afternoon replanting them.",
            "failure": "Biscuit keeps bringing you the lead and looking at you sadly. You can't face it, and it stings.",
            "critical_failure": "Biscuit finds something dead behind the shed and rolls in it, then sits on your lap. You both need a bath.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "sets": {"gloom": "-2"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Stay for tea with the neighbour",
            "key": "stay_for_a_cuppa_with_the_neighbour",
            "description": "He looks like he could use the company too.",
            "critical_success": "You drop Biscuit back and stay for tea, then for his old holiday photos, then for a long, honest talk. Turns out he's had a hard year too. You promise to check in on each other.",
            "success": "Tea, ginger biscuits and stories about his time in the merchant navy. You leave feeling a little less alone.",
            "mild_success": "A quick cup of tea at the door. He's very grateful, and it's nice to be thanked.",
            "mild_failure": "He talks about his knee for an hour. In detail. With diagrams.",
            "failure": "You meant to stay, but the small talk wears you out and you make an excuse to leave.",
            "critical_failure": "He mentions that the last dog-walker 'never came back'. He means they moved to Leeds, but it takes him a while to say so.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Say you can't today",
            "description": "Kindly. You haven't got it in you.",
            "critical_success": "He says of course, no bother at all, and Biscuit gives you a lick anyway. That evening there's a jar of homemade jam on your step.",
            "success": "He understands completely. Biscuit gives you a forgiving sniff and trots back indoors.",
            "mild_success": "It's fine. You feel a bit guilty, but you rested, and that counts.",
            "mild_failure": "Biscuit's face as the door closes will stay with you for a while.",
            "failure": "You hear Biscuit whining through the wall all evening. It's hard to switch off.",
            "critical_failure": "Biscuit escapes, runs into your house, and refuses to leave your bed. The neighbour has to come and fetch him, on one leg.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
        },
    ],
}
