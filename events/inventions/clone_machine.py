# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_clone_postcard [inventions/clone_postcard.py]: fight_the_clone_for_your_identity on a win (in 10 to 25 days)
# --- End of story links ---

# The Clone Machine

EVENT = {
    "id": "invent_clone_machine",
    "title": "The Clone Machine",
    "description": (
        "You've built a cloning machine from a photocopier and a "
        "microwave. You press the button. Out steps you, but slightly "
        "better: shinier hair, a firmer handshake, and it's already "
        "folded your laundry.\n\n"
        "Your clone smiles warmly and says it'll 'take it from here'. "
        "It's holding your keys."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Fight the clone for your identity",
            "description": "There can be only one. You were here first.",
            "critical_success": "You win, and the clone, impressed, agrees to be your twin who lives abroad. It sends you money every Christmas.",
            "success": "After a terrible scuffle in the hallway, the clone surrenders. It moves to Wales. You keep your life.",
            "mild_success": "You win, just, but the clone keeps your good jacket.",
            "mild_failure": "Your friends can't tell you apart. They side with the one with better hair.",
            "failure": "The clone wins. It's better at fighting, too. You wake up in the garden shed.",
            "critical_failure": "The clone is better at everything, including this. Your friends don't notice the swap.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Outlived by a slightly better copy of themselves",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send the clone to work for you",
            "conditions": {"flags": ["has_job"]},
            "description": "Somebody might as well go.",
            "critical_success": "The clone gets you a promotion, a raise and a corner office. You've never been in it. It's lovely.",
            "success": "The clone does a great day's work. You stay in bed. Your boss says you've 'got so much better', and a raise follows.",
            "mild_success": "The clone does fine and earns you a small raise, but tells your boss you're a vegetarian now. You're not.",
            "mild_failure": "The clone does a good job but starts dating someone from accounts in your name.",
            "failure": "The clone is so good at your job that you're now the one who has to explain things to it.",
            "critical_failure": "The clone gets you fired, then gets your job, then gets your bed.",
            "performance_lost": {"critical_failure": "-M"},
            "critical_failure_sets": {"income": 0},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "money": "+M"},
            "sets": {"income": "+2"},
        },
        {
            "label": "Make more clones",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_clone_machine",
                                "option": "fight_the_clone_for_your_identity",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_success": "The new clones have heard what happened to the last one. They're helpful, but jumpy.",
                    "failure": "The clones have had a letter from Wales. They form a workers' union at once.",
                },
            ],
            "description": "One's good. Six is better.",
            "critical_success": "Your clone army cleans the house, does the shop and starts a very good singing group. You're their manager.",
            "success": "Three clones make your life very easy. The washing-up has never been done so well.",
            "mild_success": "Two clones, both slightly worse than you. You have mixed feelings.",
            "mild_failure": "The microwave makes a clone of the photocopier. Now there are two photocopiers.",
            "failure": "The clones form a workers' union. They want weekends, a pension and the big bedroom.",
            "critical_failure": "The clones hold a vote and decide you're the one who's a copy. You're asked to leave.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Make friends with your clone",
            "description": "Who knows you better?",
            "critical_success": "Your clone becomes the best friend you've ever had. You finish each other's sentences and win every pub quiz.",
            "success": "You have a lovely evening. It laughs at your jokes, which feels great, and a bit odd.",
            "mild_success": "You get on, though it keeps correcting your posture.",
            "mild_failure": "It's like spending time with yourself on a bad day.",
            "failure": "You fall out over who gets the last biscuit. It turns out you're very stubborn.",
            "critical_failure": "It tells you every single thing that's wrong with you. It's right about all of it.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Clone"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You and your clone get on better than you dared hope. You finish each other's sentences and win every pub quiz.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+M"},
        },
    ],
}
