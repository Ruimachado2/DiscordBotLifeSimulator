# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_magician_spare_dove [cast/magician_spare_dove.py]: give_him_the_sofa on a win (in 3 to 9 days), if its conditions hold
# --- End of story links ---

# Maurice has made his own front door disappear and needs somewhere to sleep.

EVENT = {
    "id": "cast_magician_sofa",
    "title": "Just for One Night",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {"cast": {"magician": "met"}, "living": "own_place"},
    "description": "{magician} is on your step with a suitcase and a dove cage. He was practising and has made his own front door disappear, with the rest of the wall still very much there.\n\n'One night,' he says. 'Two at the outside. I can pay in tricks.'",
    "options": [
        {
            "label": "Give him the sofa",
            "conduct": "kind",
            "description": "What's the worst a sofa can do?",
            "critical_success": "He saws the sofa in half by accident and inside is a roll of old banknotes. He insists they're yours.",
            "success": "He's a tidy guest, does the washing up and files all your old bills into a neat folder.",
            "mild_success": "He stays three nights. The doves are up at five, but he does a nice breakfast.",
            "mild_failure": "He's still there on Sunday, and there are feathers in the butter.",
            "failure": "He practises in the night and your sofa vanishes.",
            "critical_failure": "He vanishes the sofa, the table and the good kettle, and can only remember how to bring back the doves.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"magician": "+2"}},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
        {
            "label": "Charge him rent",
            "conduct": "selfish",
            "description": "Real money, please. Not from behind your ear.",
            "critical_success": "He pays from his hat, and the hat won't stop. You have to ask it nicely.",
            "success": "He pays a fair rent for a week and leaves a thank-you card that is also a rabbit.",
            "mild_success": "He pays mostly in coins found in your own cushions, plus a bit of his own.",
            "mild_failure": "He pays with a note that turns back into a leaf.",
            "failure": "He makes his rent appear from your own purse, and it takes you a while to notice.",
            "critical_failure": "He attempts to conjure the rent and sets the curtains alight.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"magician": "+1"}},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
        {
            "label": "Help him get his door back",
            "description": "Then he can go home.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_magician_pick_a_card",
                                "outcome": "win",
                                "option": "show_him_a_trick_instead",
                            },
                        ],
                    },
                    "success": "You show him how your trick works, very slowly, and he does the same thing backwards. Pop: one front door.",
                    "failure": "You try your own trick on the problem. Now the windows have gone too.",
                },
            ],
            "critical_success": "You say the words backwards and the door returns with a brass knocker shaped like your face. He is deeply honoured by you.",
            "success": "After an hour of reading his notes aloud, the door pops back. He's home by supper.",
            "mild_success": "The door comes back, upside down. It'll do.",
            "mild_failure": "You bring back a door, but not his. He stretches out on your sofa while you think it over.",
            "failure": "Now the windows have gone too. He's staying longer.",
            "critical_failure": "The door reappears on top of your foot.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "sets": {"cast": {"magician": "+1"}},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
        {
            "label": "Say there's no room",
            "description": "The doves can't hear you being firm.",
            "critical_success": "He bows, says honesty is the rarest trick of all, and the next morning there's a cake on your step.",
            "success": "He finds a bed at a guest house and you keep your peace and quiet.",
            "mild_success": "He sleeps in a box on the pavement that he insists is bigger inside.",
            "mild_failure": "He looks at you, then the dove looks at you.",
            "failure": "You feel dreadful all night, listening to him not quite managing a tent trick.",
            "critical_failure": "In a huff, he makes your front door disappear too.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"magician": "-1"}},
            "failure_sets": {"cast": {"magician": "-2"}},
        },
        {
            "label": "Put him up in the caravan",
            "description": "Uncle Ron's won't mind.",
            "conditions": {
                "flags": [
                    "item_uncle_rons_caravan",
                ],
            },
            "critical_success": "He turns the caravan inside out by accident and finds a tin of Ron's savings, which he insists are yours.",
            "success": "He's snug out there, the doves are thrilled and your sofa stays where it is.",
            "mild_success": "He stays out there, but comes in for the toilet at all hours.",
            "mild_failure": "The caravan now has feathers in everything.",
            "failure": "He makes a wheel disappear. You won't be going anywhere.",
            "critical_failure": "He makes the whole caravan disappear and can only bring back the number plate. It's costly to get home from wherever it went.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "magician": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "magician": "-1",
                },
            },
        },
    ],
}
