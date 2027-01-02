# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_lost_property_officer [weird_jobs/after_job_lost_property_officer.py]: keep_the_nicest_lost_things_for_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Lost Property Officer

EVENT = {
    "id": "job_lost_property_officer",
    "stages": ["teen", "young_adult"],
    "title": "Lost Property Officer",
    "description": "You have a job at the station's lost property office. A queue of people have lost things such as one left shoe, a violin, and the key to somewhere unspecified.\n\nA man is describing his umbrella. For nine minutes.",
    "options": [
        {
            "label": "Find his umbrella",
            "description": "Go through the pile.",
            "critical_success": "You find his umbrella, and five other lost things. The station sends you a thank-you hamper.",
            "success": "You find the exact umbrella. He claps and gives you a tip.",
            "mild_success": "You find an umbrella that is nearly his. He accepts a compromise.",
            "mild_failure": "You find 40 umbrellas, none of them his.",
            "failure": "You find his umbrella and it is not his umbrella. He insists it is. You give it to him.",
            "critical_failure": "You find a huge umbrella and pull it open inside. A bag of lost scarves explodes over everyone. Three fall in love.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XS", "happiness": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_library_fine",
                            },
                        ],
                    },
                    "success": "Under the umbrella is a copy of 'Moss: A Very Long History', which you avoid touching. The umbrella is right. A tip.",
                    "mild_success": "You find the umbrella, and also a library stamp that makes you very nervous.",
                    "failure": "You find a date stamp among the umbrellas, leave in a hurry and give him whatever's nearest.",
                },
            ],
        },
        {
            "label": "Bluff and hand him any umbrella",
            "conduct": "shifty",
            "description": "Close enough.",
            "critical_success": "He loves the umbrella so much he sends you a card. It's a good card.",
            "success": "He takes it and is thrilled. He says it is better than his old one.",
            "mild_success": "He takes it and says it is lighter than he remembers.",
            "mild_failure": "He is not sure but takes it. You feel a bit bad.",
            "failure": "He looks at the umbrella for a long time and says 'no'.",
            "critical_failure": "The umbrella belongs to the station manager, who is behind him in the queue.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Keep the nicest lost things for yourself",
            "conduct": "selfish",
            "description": "Finders keepers, up to a point.",
            "critical_success": "The lost things were all for a charity sale. You get a prize for being careful with money.",
            "success": "You get a very nice coat, which fits well.",
            "mild_success": "You walk home with a nice scarf and nobody knows.",
            "mild_failure": "You keep a left glove. It is a very small crime.",
            "failure": "You are caught wearing the lost fur hat. It is not a good look for anyone.",
            "critical_failure": "The owner of the violin is a very large man in the queue. He wants it back, now.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "stress": "+S", "happiness": "+XS"},
        },
        {
            "label": "Reunite the shoe with its pair",
            "description": "Go and find the other shoe.",
            "critical_success": "The shoes belong to a famous dancer, who gives you tickets and a long hug.",
            "success": "You find the shoe's owner, who cries and gives you a tenner.",
            "mild_success": "You find the other shoe in a bin and reunite them with a small bow.",
            "mild_failure": "You find a similar shoe and call it a pair.",
            "failure": "You spend the whole day on it and the shoes are both left ones.",
            "critical_failure": "The left shoe's partner turns out to be a right boot. A man is very upset about it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+XS"},
        },
    ],
}
