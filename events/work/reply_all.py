# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_tangerine_day [work/tangerine_day.py]: double_down on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# Reply All

EVENT = {
    "id": "work_reply_all",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "Reply All",
    "description": (
        "You meant to send a private message to one colleague calling the new CEO 'a haunted tangerine in a gilet' (a sleeveless jacket). You pressed Reply All. The email went to all 4,000 staff, the board, and somehow the local radio station.\n\nThe CEO has just replied with a single word: 'Interesting.'"
    ),
    "options": [
        {
            "label": "Send a recall request",
            "description": "Recall requests always work. Probably.",
            "critical_success": "The recall works perfectly, and through some glitch it also recalls every embarrassing email anyone has ever sent. You're a hero.",
            "success": "The email vanishes from every inbox. Only three people saw it, and two of them agree with you.",
            "mild_success": "The recall half works: the email is gone, but the subject line 'RE: tangerine' remains, hanging there.",
            "mild_failure": "The recall request goes to all 4,000 staff too. Now they all go and look for the email you want back.",
            "failure": "The recall request fails, then fails again, and each failure sends another copy. The CEO now has nine.",
            "critical_failure": "The recall glitches and sends the email to every customer the company has ever had. A tangerine farm writes in to complain.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "job_performance": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_reply_all_lecturer",
                            },
                        ],
                    },
                    "success": "You've been here before, with Dr Pemberton and 'a sedative with a lanyard'. Practised hands: the email vanishes in seconds.",
                    "mild_success": "Your second great reply-all. The recall catches most of them, because this time you knew where the button was.",
                    "failure": "Dr Pemberton taught you nothing. The recall fails and sends another copy, and the CEO reads every one.",
                },
            ],
        },
        {
            "label": "Send even more",
            "key": "double_down",
            "description": "Reply All again with a picture of a tangerine.",
            "critical_success": "The CEO laughs, changes their profile picture to a tangerine and makes you Head of Morale. The gilet is retired.",
            "success": "The whole company replies with tangerine emojis. It becomes a beloved in-joke. The CEO pretends to find it funny.",
            "mild_success": "Some colleagues find it hilarious. Others report you. It balances out, roughly.",
            "mild_failure": "Nobody laughs. Nobody writes anything for ages. Then someone replies 'please remove me from this list'.",
            "failure": "The CEO books a meeting titled 'Fruit'. You're moved to the branch office on a small island.",
            "critical_failure": "You're fired by email, sent to all 4,000 staff. Someone replies 'interesting'.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "critical_failure_sets": {"income": 0},
            "performance_lost": {"mild_failure": "-S", "failure": "-M"},
        },
        {
            "label": "Apologise in person",
            "conduct": "honest",
            "description": "Bring flowers. Maybe a tangerine.",
            "critical_success": "The CEO is so moved by your honesty they confess they've always hated the gilet. You become firm friends.",
            "success": "The CEO accepts your apology and admits the gilet is 'a bit much'. You're forgiven, mostly.",
            "mild_success": "The CEO accepts the apology but eats the tangerine in front of you, slowly, without blinking.",
            "mild_failure": "You stammer so much that you accidentally call the CEO 'tangerine' to their face.",
            "failure": "The CEO's assistant won't let you in. You leave the flowers by the door. They're returned with a note saying 'Interesting.'",
            "critical_failure": "You trip on the way in and the tangerine rolls under the CEO's desk. You crawl after it. The board meeting starts.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Fake your own death",
            "conduct": "shifty",
            "description": "Not really. Just from work. For a week.",
            "critical_success": "By the time you 'come back from the dead', the company has merged and the CEO's gone. Nobody remembers the email.",
            "success": "You hide at home for a week. When you return, everyone is obsessed with a new scandal about the photocopier.",
            "mild_success": "You keep out of sight for a few days. People mostly forget, but your colleagues have sent you a sympathy card.",
            "mild_failure": "Your colleagues hold a small leaving party for you. You attend in sunglasses. They know.",
            "failure": "Your manager visits your house with a casserole and finds you playing video games in your pyjamas.",
            "money_lost": {"critical_failure": -200},
            "critical_failure": "HR processes your death properly. Your salary stops until you're declared alive again, which takes three forms and a lawyer's stamp.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
