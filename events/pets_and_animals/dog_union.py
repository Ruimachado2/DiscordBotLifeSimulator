# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_union_renewal [pets_and_animals/union_renewal.py]: give_in_to_every_demand on a win (in 7 to 18 days), if its conditions hold
# --- End of story links ---

# The Dog Wants a Pay Rise

EVENT = {
    "id": "pet_dog_union",
    "title": "Industrial Action at Home",
    "description": (
        "You come home to find {pet} sitting by the front door holding a small cardboard sign: 'FAIR TREATS FOR FAIR WORK'. The other animals in the street are gathered on the lawn behind them.\n\n{pet} won't do anything you ask until you talk about it."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Sit down and make a deal",
            "key": "sit_down_and_negotiate",
            "description": "A fair deal for everyone.",
            "critical_success": "You and {pet} agree a deal: two extra walks a week and a biscuit on Fridays. All the pets in the street copy you. You are a hero to workers.",
            "success": "A fair deal is reached. {pet} goes back to work happily and fetches your slippers with real pride.",
            "mild_success": "You agree a deal, but {pet} insists on reading all the tiny writing. Twice.",
            "mild_failure": "The talks fail over the biscuit question. {pet} sulks under the table.",
            "failure": "{pet} walks out of the talks and calls a big strike. Nobody in the street gets their slippers fetched.",
            "critical_failure_effects": {"happiness": -25},
            "critical_failure": "{pet} hires a cat to do the bargaining. You lose everything, including the sofa.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Give in to every demand",
            "conduct": "kind",
            "description": "Treats for all. You love them.",
            "critical_success": "{pet} is so happy they become the best pet in the world. They also learn to do the washing up.",
            "success": "Everything they asked for. {pet} is thrilled and the strike ends with lots of licking.",
            "mild_success": "{pet} is pleased, though they now expect a cheese course with dinner.",
            "mild_failure": "{pet} gets everything and immediately writes a longer list.",
            "failure": "The whole street's pets hear about it and come round for treats too.",
            "critical_failure": "You spend all your money on treats. {pet} is now in charge of the money at home.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M", "money": "-S"},
            "money_lost": {"critical_failure": -180},
        },
        {
            "label": "Ignore the strike",
            "key": "cross_the_picket_line",
            "description": "Fetch your own slippers. Show them.",
            "critical_success": "You fetch your own slippers so well that {pet} is impressed and gives up the strike. Respect, earned.",
            "success": "You manage fine on your own. {pet} calls off the strike, bored.",
            "mild_success": "You manage, mostly, though you trip over the picket sign twice.",
            "mild_failure": "{pet} and friends boo you every time you leave the house.",
            "failure": "You trip over three cats on the way in and land face-down in the flowerbed.",
            "critical_failure": "Every pet in the street turns their back on you, forever. Even the goldfish.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Join the strike",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "A passing neighbour sees you holding a sign saying 'MORE TREATS' outside your house. Questions are asked.",
                    "mild_failure": "You get a sunburn and a nasty look from the neighbour, who drives past.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_pigeon_union",
                                "option": "join_the_union",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've done this with pigeons. You teach {pet} a proper chant and share the biscuits. United.",
                    "failure": "Your boss sees you with a sign saying 'MORE TREATS' and asks which union this one is.",
                },
            ],
            "description": "You're underpaid too, frankly.",
            "critical_success": "You join {pet} on the picket line. Someone important sees it on the news and sends you both a hamper out of shame.",
            "success": "A lovely day on the lawn with {pet}, holding signs and eating biscuits. You feel united.",
            "mild_success": "A nice afternoon of protest, though the neighbours stare.",
            "mild_failure": "You get a sunburn and a nasty look from your boss, who drives past.",
            "failure": "Your boss sees you holding a sign saying 'MORE TREATS' outside your house. Questions are asked.",
            "critical_failure": "You end up on the local news crawling on all fours with a sign. It follows you for years.",
            "performance_lost": {"failure": "-S", "mild_failure": "-XS"},
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
    ],
}
