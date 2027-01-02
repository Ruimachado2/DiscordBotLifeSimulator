# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   depression_support_group_biscuits [depression/support_group_biscuits.py]: ask_about_a_support_group on a win (in 10 to 30 days)
# --- End of story links ---

# The Doctor's Waiting Room

EVENT = {
    "id": "gp_waiting_room",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Doctor's Waiting Room",
    "description": (
        "Someone talked you into booking an appointment. Now you're "
        "in the waiting room, under a poster about ear wax, wondering "
        "what you're going to say.\n\n"
        '"Next, please."'
    ),
    "options": [
        {
            "label": "Tell the doctor everything",
            "description": "The sleep, the cloudy head, the weeks of it.",
            "critical_success": "The doctor listens, takes it seriously and sets up a proper plan with check-ins. You walk out feeling like someone is on your side.",
            "success": "The doctor listens and explains what's going on. Just having a name for it helps.",
            "mild_success": "Ten minutes isn't long, but you get the main things said and leave with another visit booked.",
            "mild_failure": "You get halfway through before the time runs out. You're booked in again, in three weeks.",
            "failure": "You freeze and say far less than you meant to. You leave with a leaflet and a sinking feeling.",
            "critical_failure": "You finally say it all, then realise you've been talking to the receptionist. The doctor is on holiday.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"gloom": "-4"},
            "failure_effects": {"happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "knock_at_the_door",
                                "option": "tell_them_the_truth",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've said it aloud once, to the friend with the doughnuts, so the words are ready. The doctor listens and explains.",
                    "mild_success": "It comes out in the same order as it did at your front door. It's a start.",
                    "failure": "It was easier over doughnuts. You freeze and leave with a leaflet and a sinking feeling.",
                }
            ],
        },
        {
            "label": "Try the tablets",
            "description": "The doctor suggests medication. Worth a go.",
            "critical_success": "They suit you from the start. A few weeks later you notice you've been humming, and you can't remember when that started.",
            "success": "After a couple of weeks things feel less sharp. The good days start to outnumber the bad.",
            "mild_success": "They help a bit, slowly. The doctor says to give it time, and you do.",
            "mild_failure": "The first ones make you queasy for a week. The doctor will try another kind.",
            "failure": "They don't agree with you: headaches, bad sleep, and you don't feel any better yet. Back to the doctor.",
            "critical_failure": "The side effects arrive all at once: dizzy, sick and sleepless. You spend a miserable week before swapping to something else.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "money": "-S"},
            "failure_effects": {"health": "-S"},
            "sets": {"gloom": "-5"},
        },
        {
            "label": 'Say you\'re "just tired"',
            "description": "Get a blood test, get out quickly.",
            "critical_success": "The doctor sees straight through it, gently, and you end up talking anyway. It's a relief to be caught out.",
            "success": "You leave with a blood test form and nothing else. Quick, painless, pointless.",
            "mild_success": "In and out in four minutes. At least you're out of the house.",
            "mild_failure": "The doctor suggests 'more fresh air'. You nod and feel worse for having hidden it.",
            "failure": "You leave angry with yourself for not saying what's really wrong.",
            "critical_failure": "The blood test needs three tries, you faint at the sight of it, and they still don't know you're not OK.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "wait_leaflet_rack", "option": "read_it", "outcome": "loss"}
                        ]
                    },
                    "success": "You leave with a blood test form, and walk past the leaflet rack without looking at it.",
                },
            ],
        },
        {
            "label": "Ask about a support group",
            "description": "Other people who know what it's like.",
            "critical_success": "The group is warm, funny and honest. Someone describes your exact week and you laugh for the first time in ages. You go back every Tuesday.",
            "success": "Sitting in a circle of people who really understand is a strange comfort. You'll go again.",
            "mild_success": "You don't speak at the first meeting, but you listen, and the biscuits are good.",
            "mild_failure": "You find the hall, look through the window, and get too scared. Maybe next week.",
            "failure": "The group's not for you, or not yet. You leave halfway through.",
            "critical_failure": "You walk into the wrong room and spend an hour at a model railway club. Lovely people, but not quite it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}
