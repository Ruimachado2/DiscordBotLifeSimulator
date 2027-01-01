# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_cereal_mountain [daredevils/after_dare_cereal_mountain.py]: go_for_all_fourteen on a loss (in 2 to 8 days)
# --- End of story links ---

# The great cereal challenge: fourteen bowls in fourteen minutes.

EVENT = {
    "id": "dare_cereal_mountain",
    "title": "The Cereal Mountain",
    "description": (
        "Someone has bet {name} a tenner that they can't eat fourteen bowls of cereal in "
        "fourteen minutes. The bowls are lined up on the kitchen table. The milk is gold top. "
        "The cereal is the cheap chocolatey kind that turns the milk brown.\n\n"
        "A timer is set. Somebody has put on dramatic music."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Go for all fourteen",
            "description": "Spoon in each hand. No breaks.",
            "critical_success": "Fourteen bowls in eleven minutes. You ask for a fifteenth. The tenner is yours, and your name is on the fridge forever.",
            "success": "You finish the last bowl with seconds to spare. Champion of the kitchen.",
            "mild_success": "Twelve bowls before the timer. You don't win, but everyone's in awe.",
            "mild_failure": "Bowl nine. You have to lie down on the kitchen floor.",
            "failure": "Bowl eleven. You spend the evening very unwell.",
            "critical_failure": "Bowl thirteen goes down. Bowl fourteen is raised. You swell like a soaked bran flake and keel over into it, spoon aloft. The other contestants finish in respectful silence.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+S", "social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_ghost_pepper_challenge",
                                "option": "eat_it_in_one_go",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After that pepper, fourteen bowls of cold milk feel like medical care. You finish with seconds to spare.",
                    "mild_success": "Twelve bowls. Your stomach has been through worse, and it was very small and red.",
                    "failure": "Bowl eleven. Somewhere deep down, the pepper wakes up. You spend the evening very unwell.",
                },
            ],
            "deadly": "Defeated by the fourteenth bowl",
        },
        {
            "label": "Pace yourself",
            "description": "Slow and steady. Like a cereal tortoise.",
            "critical_success": "Your steady rhythm wins it on the last second. A masterclass in pacing.",
            "success": "You finish all fourteen in fourteen minutes exactly. A tidy win.",
            "mild_success": "Eleven bowls. Respectable. You get a fiver as a consolation prize.",
            "mild_failure": "You pace so slowly that the cereal goes soggy. You lose, soggily.",
            "failure": "You pace into a deep, chocolatey nap.",
            "critical_failure": "You fall asleep face down in bowl six.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"health": -20},
            "critical_failure_effects": {"health": -15, "social": -15},
        },
        {
            "label": "Eat one bowl and call it brunch",
            "description": "You're not a fool. You're hungry.",
            "critical_success": "The best bowl of cereal you've ever had. A perfect morning.",
            "success": "A lovely bowl of cereal. Everyone boos, but you're full and happy.",
            "mild_success": "One bowl, slightly soggy. Fine.",
            "mild_failure": "Everyone calls you a coward and eats the rest themselves.",
            "failure": "You have to pay the tenner for 'wasting cereal'.",
            "critical_failure": "The person who set the bet eats all thirteen others and wins your respect forever.",
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Become the referee",
            "description": "Somebody needs to hold the stopwatch.",
            "critical_success": "You referee so well that you're asked to run the town's first official cereal league.",
            "success": "You run a fair contest. Everyone respects your timing.",
            "mild_success": "Mostly fair. Some disputes about what counts as a bowl.",
            "mild_failure": "You drop the stopwatch in the milk.",
            "failure": "You're accused of cheating for the other side.",
            "critical_failure": "The contest descends into a cereal fight. You're the main target.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
