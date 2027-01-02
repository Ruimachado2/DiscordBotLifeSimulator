# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_jar_stall [hairdressers/jar_stall.py]: offer_marketing_advice on a win (in 5 to 14 days)
# --- End of story links ---

# The Barber's Experimental Balm

EVENT = {
    "id": "hair_beard_of_bees",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Barber's Experimental Balm",
    "description": "The barber has made a hair balm from honey, lard and 'something from the vegetable patch'. He'd like a volunteer. A bee is already interested.",
    "options": [
        {
            "label": "Volunteer your head",
            "description": "Free is free.",
            "critical_success": "Your hair has never been so shiny. Bees follow you home like royal guards, and hurt nobody.",
            "success": "Glossy, soft and only slightly sticky. You're delighted.",
            "mild_success": "Very shiny. You have to keep shooing one persistent bee.",
            "mild_failure": "You stick to the headrest and it takes warm water to free you.",
            "failure": "You're chased to the duck pond by every stripy insect there is.",
            "critical_failure": "Your head sets solid like a toffee apple. It takes a week to crack.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "deadly": "Followed by bees for one gloss too many",
        },
        {
            "label": "Offer marketing advice",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_jar_stall",
                                "option": "sell_it_with_a_flourish",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "He remembers your Saturday on the stall, believes every word on your label and gives you a bit of money for it.",
                    "failure": "'It sold without a slogan,' he says, and then yours is quoted in a complaint.",
                },
            ],
            "description": "He needs a name and a jar.",
            "critical_success": "'Barber's Glue' sells out by teatime. He makes sure you get a share of the money.",
            "success": "He loves your label design and gives you a bit of money for it.",
            "mild_success": "He likes the idea but keeps the name 'Lard Surprise'.",
            "mild_failure": "He takes your advice so badly that he names it after you.",
            "failure": "Your slogan is quoted in a complaint.",
            "critical_failure": "The council's trading officer reads your label aloud at a public meeting, in a flat voice.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S"},
            "failure_sets": {
                "rep": {
                    "council": "-1",
                }
            },
        },
        {
            "label": "Politely decline",
            "description": "Back away from the jar.",
            "critical_success": "The next volunteer's head attracts a swarm. You look wise, and people start asking your opinion on things.",
            "success": "You escape with a normal head.",
            "mild_success": "You decline, but he dabs a bit behind your ear for luck.",
            "mild_failure": "He looks so hurt that you take a jar home, where it attracts ants.",
            "failure": "You back into the shelf and wear a good deal of it anyway.",
            "critical_failure": "You back out of the door into the bee.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_beard_of_bees",
                                "option": "volunteer_your_head",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "Once was enough. You're out of the door before he has the lid off.",
                    "failure": "The bees remember you from last time and don't care that you said no.",
                },
            ],
        },
    ],
}
