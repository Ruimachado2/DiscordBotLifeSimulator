# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_bin_whisperer [weird_jobs/after_job_bin_whisperer.py]: just_empty_them on a loss (in 2 to 8 days)
#   after_job_bin_whisperer_well [weird_jobs/after_job_bin_whisperer_well.py]: just_empty_them on a win (in 2 to 8 days)
# --- End of story links ---

# The Bin Whisperer

EVENT = {
    "id": "job_bin_whisperer",
    "faction": "council",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Bin Whisperer",
    "description": (
        "The council's bins have been feeling neglected, and three of them have started "
        "refusing rubbish. You've been hired as the town's first Bin Whisperer, to listen "
        "to the bins' worries and win back their trust.\n\n"
        "Your first client is a recycling bin on Elm Road. It feels misunderstood."
    ),
    "options": [
        {
            "label": "Listen with an open heart",
            "conduct": "kind",
            "description": "Sit by the bin. Let it share.",
            "critical_success": "The bin opens up about everything. By the end you're both crying, and the street's recycling rate doubles overnight.",
            "success": "The bin feels heard. It starts accepting cardboard again. The council gives you a certificate.",
            "mild_success": "The bin takes the cardboard but still won't take glass. Healing takes time.",
            "mild_failure": "The bin talks for six hours about a yoghurt pot from 2016. You don't get to any other bins.",
            "failure": "The bin says far too much, and the rest of Elm Road hears everything. Now all the bins are upset.",
            "critical_failure": "The bin can't manage without you. It rolls itself to your house every night and waits outside.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S", "money": "+XS"},
            "sets": {"rep": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "council": {
                                "max": -3,
                            },
                        },
                    },
                    "success": "The bin has heard what the council thinks of you, and feels nobody wants either of you. It opens right up.",
                    "mild_success": "The bin has heard about your council file and is careful, but takes some cardboard.",
                    "failure": "The bin has read your council file. So, now, has all of Elm Road.",
                },
            ],
        },
        {
            "label": "Group therapy for bins",
            "description": "All the bins on the street, in a circle.",
            "critical_success": "The bins heal together. They form a choir that sings on bin day. The street has never been cleaner or more tuneful.",
            "success": "The bins share their feelings and agree to work as a team. Rubbish collection runs smoothly for the first time in years.",
            "mild_success": "Most of the bins get along. The little food bin sits apart, sulking.",
            "mild_failure": "The green bins and the black bins have a bitter feud nobody told you about. Lids are thrown.",
            "failure": "The bins gang up on you. You're chased down the street by a row of wheelie bins.",
            "critical_failure": "The bins march on the town hall. The council blames you. You're blamed in the local paper.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "money": "+S"},
            "failure_effects": {"stress": 20, "health": -15},
        },
        {
            "label": "Just empty them",
            "description": "Maybe they just want emptying.",
            "critical_success": "It turns out that's all they wanted. The bins are thrilled. You're the most efficient Bin Whisperer in the land.",
            "success": "The bins sigh with relief as you empty them. Practical solutions win the day.",
            "mild_success": "The bins are emptied but they feel a bit used. Still, the street looks better.",
            "mild_failure": "You get a lid slammed on your fingers. The bin says it's 'not about the rubbish'.",
            "failure": "The bins think you're dismissing their feelings. They refuse to open for a week.",
            "critical_failure": "One bin swallows your phone in protest. You hear it ringing inside for three days, then you have to buy a new one.",
            "checks": {"fitness": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "fitness": "+S"},
            "money_lost": {"critical_failure": -120},
        },
    ],
}
