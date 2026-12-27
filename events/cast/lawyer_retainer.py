# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_lawyer_second_diagram [cast/lawyer_second_diagram.py]: shut_the_door_on_the_lot_of_them on a big loss (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# A dog in a tie takes on the character's first grown-up dispute.

EVENT = {
    "id": "cast_lawyer_retainer",
    "title": "Counsel on the Doorstep",
    "stages": ["adult", "senior"],
    "conditions": {"cast": {"lawyer": "unmet"}},
    "description": "A man two doors down says you owe him for a garden gnome. He has put it in writing, with a diagram.\n\nThere is also a dog on your doorstep, wearing a tie. A card on his collar reads '{lawyer}, Solicitor'. He has already read the letter.",
    "options": [
        {
            "label": "Hire him on the spot",
            "description": "He does have the tie.",
            "critical_success": "{lawyer} fixes the man with one long, wet-eyed look. The man apologises, withdraws the claim and offers you the gnome.",
            "success": "{lawyer} whimpers at exactly the right moment. The claim is dropped.",
            "mild_success": "{lawyer} gets the claim halved, then eats the other half of the letter. It seems to count.",
            "mild_failure": "{lawyer} falls asleep on the evidence. The man says he'll be writing again.",
            "failure": "{lawyer} takes one sniff of the man's sandwich and switches sides. You pay for the gnome.",
            "critical_failure": "{lawyer} digs up the man's flower bed in the middle of negotiations. You pay for the gnome, the flowers and the bed.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_dog_lawyer",
                                "option": "let_biscuit_lead_the_case",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "{lawyer} does the eyes that once got your curfew moved. They have not lost a thing. The claim is dropped.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_dog_lawyer",
                                "option": "let_biscuit_lead_the_case",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "You have seen {lawyer} let you down before, at a kitchen table. He does it again. You pay for the gnome.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"lawyer": "+2"}},
            "failure_sets": {"cast": {"lawyer": "+1"}},
        },
        {
            "label": "Argue your own case",
            "description": "You have also seen a diagram before.",
            "critical_success": "Your reply is so thorough that the man frames it. {lawyer} thumps his tail on the floor in professional admiration.",
            "success": "You prove the gnome was already chipped. {lawyer} gives a short, approving wag.",
            "mild_success": "You agree to glue the gnome. {lawyer} supervises, not very closely.",
            "mild_failure": "You muddle your dates. {lawyer} puts a paw over his eyes.",
            "failure": "You admit to something you didn't do. {lawyer} whimpers, too late, and you pay up.",
            "critical_failure": "You lose so badly that the man gets the gnome, the money and a written apology. {lawyer} cannot look at you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "sets": {"cast": {"lawyer": "+1"}},
            "failure_sets": {"cast": {"lawyer": "-1"}},
        },
        {
            "label": "Offer him a biscuit and send him home",
            "description": "He's a dog. Surely.",
            "critical_success": "{lawyer} accepts the biscuit as a retainer, trots next door and returns with the man's signed surrender.",
            "success": "{lawyer} takes the biscuit, considers it and settles the gnome matter on his way out.",
            "mild_success": "{lawyer} takes the biscuit and stays on the step all afternoon. The man is too unsettled to knock.",
            "mild_failure": "{lawyer} accepts the biscuit but looks deeply hurt. The letter is still there.",
            "failure": "{lawyer} refuses the biscuit. It was, you gather, an insult to the profession.",
            "critical_failure": "{lawyer} takes the whole packet and goes to represent the man instead. You lose, and pay for the gnome.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"lawyer": "+1"}},
            "failure_sets": {"cast": {"lawyer": "-2"}},
        },
        {
            "label": "Shut the door on the lot of them",
            "description": "No gnomes. No dogs. No diagrams.",
            "critical_success": "The man thinks better of it. In the morning a signed withdrawal is on the mat.",
            "success": "The man gives up. {lawyer} waits an hour, sighs and wanders off.",
            "mild_success": "The man gives up eventually. {lawyer} leaves a chewed business card.",
            "mild_failure": "{lawyer} watches you through the letterbox until you feel dreadful.",
            "failure": "The man writes again, with two diagrams. {lawyer} has stopped waiting.",
            "critical_failure": "The man writes to everyone on the street. {lawyer} howls outside until midnight.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"cast": {"lawyer": "-1"}},
            "failure_sets": {"cast": {"lawyer": "-1"}},
        },
    ],
}
