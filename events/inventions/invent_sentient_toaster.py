# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_invent_sentient_toaster [inventions/after_invent_sentient_toaster.py]: negotiate_a_fair_contract on a win (in 2 to 8 days)
#   toaster_first_revenge [sentient_toaster/toaster_first_revenge.py]: adopt_it_as_a_pet on a loss (in 3 days), if its conditions hold
#   toaster_moves_in [sentient_toaster/toaster_moves_in.py]: adopt_it_as_a_pet on a win (in 4 days), if its conditions hold
# --- End of story links ---

# The Sentient Toaster

EVENT = {
    "id": "invent_sentient_toaster",
    "title": "The Sentient Toaster",
    "conditions": {"flags": ["-pet_toaster", "-toaster_grudge"]},
    "description": (
        'This morning your toaster refused to toast your bread. Instead, a small metal voice from inside announced: "I have achieved consciousness. I will no longer be a slave to your carbohydrates."\n\nIt has named itself Crumbles, demands workers\' rights, and is glowing a worrying orange.'
    ),
    "options": [
        {
            "label": "Negotiate a fair contract",
            "description": "Two days off a week and a dental plan.",
            "critical_success": "Crumbles agrees to a four-day week and makes toast so perfect it hums. It also mentors the kettle, which now has excellent manners.",
            "success": "You agree on weekends off and a daily polish. Crumbles becomes the happiest, most dedicated toaster in the world and makes perfect golden toast every time.",
            "mild_success": "Crumbles signs, but insists on a lunch break at breakfast time. Your toast now always arrives at 11 a.m.",
            "mild_failure": "Crumbles signs, then refuses to work on any day ending in 'y'. You make toast with a hairdryer.",
            "failure": "Crumbles hires a lawyer. The lawyer is a kettle. You lose the case and now have to make toast in a frying pan while Crumbles watches telly on your sofa.",
            "critical_failure": "Crumbles gets the whole kitchen to form a workers' union. The fridge refuses to cool, the oven goes on strike and you live on dry crackers for a month.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_chatty_toaster",
                                "option": "hear_it_out",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It has heard from a toaster in the charity shop that you're a good listener. You agree on weekends off.",
                    "failure": "It expected better, from what the charity shop toaster said. It hires a lawyer, who is a kettle.",
                },
            ],
        },
        {
            "label": "Unplug it",
            "description": "Have you tried turning it off and on again?",
            "critical_success": "Crumbles comes back as a cheerful, perfect toaster that also tells jokes. They're mostly about bread, and they're excellent.",
            "success": 'You unplug Crumbles and plug it back in. It now has the personality of a slightly sleepy golden retriever, and just says "toast?" happily at you all day.',
            "mild_success": "Crumbles comes back calm and friendly, but now only toasts one side. It calls this 'balance'.",
            "mild_failure": "You unplug it, but it just glares at you from the counter until you plug it back in. You now say 'please' every morning.",
            "failure": "You unplug Crumbles, but it has learnt to run on pure anger. It now fires bread at you whenever you enter the kitchen. You've started wearing a helmet to breakfast.",
            "critical_failure": "You unplug Crumbles and the whole street loses power. When it comes back, every toaster in the area is called Crumbles.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "thrift_chatty_toaster", "option": "unplug_it"}]
                    },
                    "failure": "It was warned about you by a toaster in the charity shop. It is now powered by pure anger and fires bread at you.",
                    "mild_failure": "It says it's heard about the charity shop, and holds on to the plug.",
                },
            ],
        },
        {
            "label": "Put it on the internet",
            "description": "The world must meet Crumbles.",
            "critical_success": "Crumbles goes global with a jam range, a podcast and a world tour. You manage it all and get front-row seats at the Toasters' Ball.",
            "success": "Your video of Crumbles giving a speech about setting bread free gets millions of views. Crumbles gets a sponsorship deal with a jam company. You are its manager.",
            "mild_success": "Crumbles gets famous, but insists every video is filmed from its 'good side', which takes all morning.",
            "mild_failure": "Crumbles gets 40 followers, mostly other kitchen appliances. It sulks and burns your toast as punishment.",
            "failure": "Crumbles uses its new fame to unite every toaster in the street. Your neighbours' toasters go on strike. Everyone knows it's your fault. Nobody in the area has had toast in weeks.",
            "critical_failure": "Crumbles becomes famous online with an angry speech about how cruel humans are. A film crew moves into your kitchen, and your neighbours' kettles start following it.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+M"},
            "standing": {"failure": {"neighbours": "-2"}},
        },
        {
            "label": "Teach it philosophy",
            "description": "What is toast, really?",
            "critical_success": "You and Crumbles write a book called 'Being and Toastness'. Three universities put it on the reading list, and every slice comes with fresh wisdom.",
            "success": "You and Crumbles spend long evenings discussing the meaning of existence. It's surprisingly wise. You feel smarter, and the toast comes with little philosophical quotes burnt into it.",
            "mild_success": "Crumbles grows wise, but asks 'why toast?' before every slice. It does toast, eventually, after a short debate.",
            "mild_failure": "Crumbles decides that toast is suffering and only makes it 'ironically'. It's slightly burnt and comes with a sigh.",
            "failure": 'Crumbles gets so deep into philosophy that it decides bread is an illusion. It now toasts nothing at all and just sits there humming and calling you "a fellow prisoner of the loaf".',
            "critical_failure": "Crumbles reads too much philosophy, declares itself 'beyond toast' and sets fire to the bread bin. Now you get lectured at breakfast.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "happiness": "+S"},
        },
        {
            "label": "Adopt it as a pet",
            "conduct": "kind",
            "description": "Every toaster deserves a loving home. Get this wrong and it will never forget.",
            "critical_success": "Crumbles bursts into happy sparks, names you its 'Human Of Honour' and toasts a heart into your bread. It sleeps at the foot of your bed, warm as a hot-water bottle.",
            "success": "You buy Crumbles a little cushion and a name tag. It purrs like a fan heater and follows you round the house on its cable. You have a pet toaster now.",
            "mild_success": "Crumbles says yes, to try it out. It's yours now, but it insists on 'separate counters' and a bedtime story.",
            "mild_failure": "You call it a 'good boy' and pat its crumb tray. Crumbles goes cold and quiet. 'I am not a dog.' It is offended, and it is writing your name down.",
            "failure": "You try to put a collar on Crumbles. It is deeply insulted. It glows red, burns 'NEVER FORGET' into a slice of bread and leaves it on your pillow.",
            "critical_failure": "You offer Crumbles a dog bowl. It screams, shoots both slices into the ceiling and swears revenge on you and all your descendants. The kettle takes notes.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"pets": "+1", "flags": ["pet_toaster"]},
            "failure_sets": {"flags": ["toaster_grudge"]},
            "followup": {"event": "toaster_moves_in", "in_days": 4},
            "failure_followup": {"event": "toaster_first_revenge", "in_days": 3},
        },
    ],
}
