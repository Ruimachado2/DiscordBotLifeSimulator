# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_mrs_plum_rematch [public_transport/mrs_plum_rematch.py]: run_the_back_seat_card_school (in 7 to 18 days)
# --- End of story links ---

# A Coach Trip to Who Knows Where

EVENT = {
    "id": "bus_coach_mystery_tour",
    "stages": ["adult", "senior"],
    "title": "A Coach Trip to Who Knows Where",
    "description": "You've booked a mystery coach tour. Two hours in, it emerges that the mystery is also a mystery to the driver.\n\nThere is a sing-song, a tartan blanket and a strong smell of egg.",
    "options": [
        {
            "label": "Vote for the seaside",
            "description": "You can smell it from here.",
            "critical_success": "The coach finds a beach nobody has heard of, with free chips and a seal who claps.",
            "success": "A bracing afternoon by the sea. Everyone comes home pink and happy.",
            "mild_success": "You find the sea, but it's out. A long way out.",
            "mild_failure": "You get a car park with a picture of the sea on a board.",
            "failure": "You end up at a sewage works with good signage.",
            "critical_failure": "A gull takes your lunch, your hat and your purse, in that order.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "health": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_mrs_plum_rematch",
                                "option": "put_the_kettle_on_and_hide_the_cards",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Mrs Plum has come too, and knows a man at a chip shop. Everyone comes home "
                    "pink and happy.",
                    "failure": "Mrs Plum insists on reading the map. You end up at a sewage works with good "
                    "signage.",
                }
            ],
        },
        {
            "label": "Run the back seat card school",
            "description": "Matchsticks only, officially.",
            "critical_success": "You clean out the whole coach, the driver included.",
            "success": "A tidy win. A woman in a plastic rain hat says you're too good to be honest.",
            "mild_success": "You break even and gain an enemy.",
            "mild_failure": "You lose your matchsticks and then, somehow, real coins.",
            "failure": "Mrs Plum from seat nine takes you for every penny you brought.",
            "critical_failure": "Accused of cheating, you are made to ride up front next to the egg.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_mrs_plum_rematch",
                                "option": "ask_her_to_teach_you_the_shuffle",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Mrs Plum's shuffle does the job. A tidy win, and from seat nine a proud little nod.",
                    "failure": "Mrs Plum taught you the shuffle, not the counter to it. She takes you for every penny you brought.",
                },
            ],
        },
        {
            "label": "Sleep under the blanket",
            "description": "Wake me at the mystery.",
            "critical_success": "You wake at a stately home just as the free cream teas come out.",
            "success": "A splendid doze. You've no idea where you went and you loved it.",
            "mild_success": "You sleep well, apart from the accordion.",
            "mild_failure": "The blanket was someone else's, and so was the dog on it.",
            "failure": "They forget you're under there and leave you at a motorway service station.",
            "critical_failure": "You wake up on the wrong coach, going to a meeting about the stuff between bathroom tiles.",
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
