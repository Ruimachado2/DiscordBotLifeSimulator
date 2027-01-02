# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   radio_the_ham [local_radio/the_ham.py]: enter_guess_the_weight_of_the_ham on a win (in 1 to 4 days)
# --- End of story links ---

# The Roadshow Arrives

EVENT = {
    "id": "radio_roadshow",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Roadshow Arrives",
    "description": "The Puddle FM Roadshow, which is a van with one speaker, has parked by the war memorial and is looking for contestants.",
    "options": [
        {
            "label": "Enter Guess the Weight of the Ham",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_the_ham",
                                "option": "eat_it_yourself_patiently",
                            },
                        ],
                    },
                    "success": "You know exactly what a ham weighs, having once eaten your way through one. You win another very large one.",
                    "mild_failure": "You guess high. The last ham felt much heavier by the end.",
                },
            ],
            "description": "Lift nothing. Look hard.",
            "critical_success": "You're right to the gram. The ham is yours and the crowd carries it home behind you.",
            "success": "Close enough to win. A very large ham.",
            "mild_success": "Second place: the reserve ham, which is still enormous.",
            "mild_failure": "You guess the weight of a horse.",
            "failure": "You pick up the ham, which is against the rules, and there's booing.",
            "critical_failure": "You drop the ham in the fountain and are asked to pay for it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Join the welly throwing",
            "description": "Aim away from the van.",
            "critical_success": "Your welly clears the memorial, the chemist and the parish boundary. The crowd goes wild.",
            "success": "A magnificent throw and a rosette.",
            "mild_success": "A respectable throw, slightly sideways.",
            "mild_failure": "The welly goes straight up and comes straight down.",
            "failure": "You hit the van's only speaker.",
            "critical_failure": "The welly lands on Mayor {mayor}'s hat during a live link.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
        },
        {
            "label": "Heckle from the chip stand",
            "description": "With your mouth full.",
            "critical_success": "Your heckles are so good that you're invited up to co-host.",
            "success": "The crowd loves it. So does the man with the van.",
            "mild_success": "One good line, then you choke slightly.",
            "mild_failure": "The presenter has a clever answer ready.",
            "failure": "He has several, and a microphone.",
            "critical_failure": "He spends the rest of the broadcast describing your coat.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "personality": {
                    "outgoing": {
                        "min": 1,
                    },
                },
            },
        },
        {
            "label": "Offer to drive the van",
            "description": "You have the licence for it.",
            "critical_success": "You take the roadshow on a very successful tour of three villages and are paid well.",
            "success": "Smooth driving. They slip you something for your trouble.",
            "mild_success": "You get there, though the speaker falls off once.",
            "mild_failure": "You stall in the middle of the precinct with the jingle playing.",
            "failure": "You reverse into a bollard.",
            "critical_failure": "You drive off with the presenter still on the pavement, live.",
            "conditions": {
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
        {
            "label": "Sing your jingle from the van",
            "description": "The crowd may know it.",
            "critical_success": "The whole square sings it back. The man with the van weeps and hands you the takings from the bucket.",
            "success": "Three notes in and the queue at the chemist has joined you. A lovely, loud afternoon.",
            "mild_success": "They sing along, though with different words about the bin lorry.",
            "mild_failure": "Someone shouts that it has been in their head since you wrote it, and not kindly.",
            "failure": "You forget your own jingle and have to be prompted by a child.",
            "critical_failure": "The crowd remembers exactly whose tune it is and chases the van, with you in it.",
            "conditions": {
                "happened": [
                    {"event": "radio_jingle", "option": "write_a_banger", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
