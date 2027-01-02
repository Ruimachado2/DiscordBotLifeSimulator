# The Rebel Phase

EVENT = {
    "id": "rebel_phase",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "The Rebel Phase",
    "description": (
        "Your parents just made a rule: be home by 10 p.m. Everyone else gets to stay out until midnight. It's not fair, and you're sick of being treated like a child.\n\nTonight there's a concert across town."
    ),
    "options": [
        {
            "label": "Sneak out",
            "description": "What they don't know won't hurt them.",
            "critical_success": "The band pulls you on stage for the last song, and you're back in bed before anyone notices. Nobody will ever know.",
            "success": "Best concert of your life, and you're back in bed before anyone notices.",
            "mild_success": "The concert is great and you're not caught, but you rip your jeans climbing back in and have to hide them for a year.",
            "mild_failure": "Nobody sees you get back, but the concert band is still on your wrist at breakfast. Your parents say nothing. That is worrying.",
            "failure": "Your mum is waiting in the kitchen when you climb back in. Grounded.",
            "critical_failure": "You get stuck halfway through your bedroom window. Your parents find you there at 7 a.m. and take photos before helping.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Argue for more freedom",
            "description": "Make your case like an adult.",
            "critical_success": "Your argument is so good that your parents get rid of the rule and ask you to help plan the family's money.",
            "success": "Your parents are impressed and agree that you can stay out later.",
            "mild_success": "Your parents agree to 11 p.m., on condition that you text them every hour. Every single hour.",
            "mild_failure": "Your parents listen politely, then keep the 10 p.m. rule 'for now'. At least nobody shouted.",
            "failure": "The argument turns into a shouting match. You now have to be home by 9 p.m.",
            "critical_failure": "Halfway through your speech your voice cracks and you walk out angrily. You now have to be home by 8 p.m. and the wifi goes off at nine.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Dye your hair blue",
            "description": "If you can't go out, at least make a statement.",
            "critical_success": "It's the perfect electric blue. A local band asks you to be in their music video and three teachers ask who your stylist is.",
            "success": "It looks amazing. Everyone at school wants to know who did it.",
            "mild_success": "It's blue, mostly, apart from a stubborn orange streak at the back that you decide is 'a feature'.",
            "mild_failure": "It comes out a dull, muddy blue-green. A few people say they like it, but they don't sound sure.",
            "failure": "It turns out green. Very, very green.",
            "critical_failure": "Your hair comes out purple, your hands blue and the bath bright green. Cleaning between the bathroom tiles is now one of your jobs.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_fringe_at_midnight",
                                "option": "cut_it_straight",
                                "outcome": ["win", "mild_failure", "failure"],
                            }
                        ]
                    },
                    "success": "A blue fringe, the one you cut at midnight, finally doing what it was born to do. Everyone at school wants to know who did it.",
                    "mild_success": "The blue is good. It draws a lot of attention to the fringe, which is a mixed blessing.",
                    "failure": "It turns out green, starting with the fringe you cut yourself. Very, very green.",
                }
            ],
        },
        {
            "label": "Follow the rules",
            "description": "Choose your fights.",
            "critical_success": "Your parents are so impressed that they let you stay out later and buy you tickets to the band's next show.",
            "success": "Your parents notice and start trusting you more.",
            "mild_success": "Your parents notice, though their idea of a reward is letting you choose what's for dinner on Thursday.",
            "mild_failure": "You get an early night, then hear about the concert at school for the whole of the next week.",
            "failure": "You spend the night scrolling through everyone's concert videos.",
            "critical_failure": "You stay in, and the band announces it was their final concert ever. Someone famous turned up. Everyone was there except you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-XS", "intelligence": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_dog_lawyer"}]},
                    "success": "Your parents notice. After the business with Biscuit as your lawyer, a quiet night in is deeply reassuring to them.",
                    "mild_success": "Your dad is so relieved not to be facing Biscuit again that you get to choose Thursday's dinner.",
                    "failure": "You spend the night scrolling through everyone's concert videos while Biscuit watches, still in the tie, offering no help at all.",
                }
            ],
        },
    ],
}
