# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_sandwich_yesterday [time_travel/after_time_sandwich_yesterday.py]: send_it_back on a win (in 2 to 8 days)
# --- End of story links ---

# Yesterday's Sandwich

EVENT = {
    "id": "time_sandwich_yesterday",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.6,
    "title": "Yesterday's Sandwich",
    "description": "You open your lunch and find a sandwich you ate yesterday. It is the same sandwich, same crumbs, same bite taken out of the corner. It's also, quite clearly, still warm.\n\nIt appears to have arrived in the wrong order.",
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You've had a whole week twice before now. A second sandwich is nothing, and a very good one.",
                    "failure": "It tastes faintly of microwaved curry, like everything that's been round the loop.",
                }
            ],
            "label": "Eat it again",
            "description": "Free lunch.",
            "critical_success": "It's the best sandwich you've ever had, and it tastes of the exact moment you first liked sandwiches.",
            "success": "It tastes just as good the second time. A rare example of time being kind.",
            "mild_success": "It tastes fine, a little familiar, a little repetitive. You finish it anyway.",
            "mild_failure": "It tastes fine, but you feel strangely like you're being watched by yesterday's you.",
            "failure": "Halfway through you remember the pickle was a mistake the first time as well.",
            "critical_failure": "You eat it and get the same stomach ache as yesterday, exactly on time.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Send it back",
            "description": "Pop it in the post box.",
            "critical_success": "The sandwich vanishes with a gentle pop, and yesterday-you gets a lovely surprise. A thank-you note arrives.",
            "success": "The sandwich vanishes. You assume yesterday is happy. You are happy.",
            "mild_success": "The sandwich vanishes, and you vaguely recall being given a second one yesterday. Oh well.",
            "mild_failure": "The sandwich vanishes, then you find a note: 'Thanks, but I was full.'",
            "failure": "The sandwich comes straight back, now with a bite taken out of the other corner.",
            "critical_failure": "The sandwich returns every five minutes, a little more stale each time. It's a very specific kind of haunting.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "time_lost_five_minutes"}]},
                    "success": "Your colleague is delighted. You mention the day you got five minutes back, and they say they've always wondered where theirs went.",
                    "failure": "Your colleague asks why it's warm. You start on the five minutes, the toast and the kettle, and they move desks.",
                }
            ],
            "label": "Share it with a colleague",
            "conduct": "kind",
            "conditions": {"flags": ["has_job"]},
            "description": "Don't waste it.",
            "critical_success": "Your colleague loves it and returns the favour with a sandwich from tomorrow. Now they owe you sandwiches.",
            "success": "Your colleague is delighted and says it's the best lunch they've had. You have a nice chat.",
            "mild_success": "Your colleague takes half and says it's a bit odd. They eat it anyway.",
            "mild_failure": "Your colleague says they had one just like it yesterday. You both stare at the empty wrapper.",
            "failure": "Your colleague asks why the sandwich is warm. You have no good answer.",
            "critical_failure": "Your colleague gets a bad feeling and tells HR you're 'doing something with lunches'.",
            "performance_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
        },
        {
            "label": "Bin it",
            "description": "It's a bit suspicious.",
            "critical_success": "You bin it and the bin gives a tiny round of applause. You feel strangely pleased with yourself.",
            "success": "The sandwich goes in the bin. The universe seems fine with this decision.",
            "mild_success": "You bin it and feel a bit wasteful. You buy a meal deal to apologise.",
            "mild_failure": "You bin it, then it reappears on your desk, in a nicer wrapper.",
            "failure": "You bin it, then immediately regret it because you're really hungry.",
            "critical_failure": "You bin it and the bin sends it back to you, along with the rest of the bin's contents.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS", "money": "-XS"},
        },
    ],
}
