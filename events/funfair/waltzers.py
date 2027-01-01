# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fair_waltzers [funfair/after_fair_waltzers.py]: hold_everyone_s_coats on a loss (in 2 to 8 days)
# --- End of story links ---

# Scream If You Want to Go Faster

EVENT = {
    "id": "fair_waltzers",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Scream If You Want to Go Faster",
    "description": (
        "The lad who spins the waltzer cars has clocked you. He has one hand on the back of "
        "your seat and the look of someone who has never once been sick."
    ),
    "options": [
        {
            "label": "Scream for faster",
            "description": "Give him what he wants.",
            "critical_success": "You go so fast that you see next week. You step off perfectly steady and the lad offers you his chewing gum, the highest honour there is.",
            "success": "A glorious, shrieking blur. You feel about nine feet tall for the rest of the day.",
            "mild_success": "It's brilliant until the last thirty seconds, which are only quite good.",
            "mild_failure": "You scream once and he takes it personally. You walk sideways all the way to the bus stop.",
            "failure": "Your shoe leaves at speed and is never recovered. A new pair is needed.",
            "critical_failure": "The lad takes you at your word. Your car leaves the ride altogether and clears the church. You are screaming for faster the whole way down, and then not at all.",
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "happiness": "+M", "stress": "-S"},
            "sets": {"flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_roundabout_spin",
                                "option": "lie_in_the_middle_and_take_it",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "After your stretch on the roundabout, this is a gentle rock. You scream anyway, out of politeness.",
                    "failure": "You were unbeatable on the roundabout. Your shoe wasn't, and it leaves at speed. A new pair is needed.",
                },
            ],
            "deadly": "Flung off the waltzers into the next county",
        },
        {
            "label": "Sit very still",
            "description": "Dignity. Both hands on the bar.",
            "critical_success": "You ride the whole thing with the face of a judge. The lad gives up and applauds.",
            "success": "You stay serene and dry-mouthed. Onlookers assume you're a professional.",
            "mild_success": "You keep your dignity and lose only the feeling in your fingers.",
            "mild_failure": "Your face freezes in a grimace that lasts until teatime.",
            "failure": "The ride photo shows your mouth open like a bin. It's up on the big screen.",
            "critical_failure": "You slide the length of the seat and end up in a stranger's lap for the entire ride.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Hold everyone's coats",
            "description": "Someone has to.",
            "critical_success": "While guarding a stranger's coat you're given a toffee apple, a compliment and a standing invitation to their barbecue.",
            "success": "You have a lovely sit down and hear all the best gossip from the other coat holders.",
            "mild_success": "A quiet ten minutes under a heap of anoraks. Warm, at least.",
            "mild_failure": "You're holding nine coats and one of them is damp in a way you can't place.",
            "failure": "You hand the wrong coat to the wrong person. The argument goes on past closing.",
            "critical_failure": "A goose takes the best coat while your back is turned. The owner blames you entirely.",
            "difficulty": "easy",
            "effects": {"social": "+S"},
        },
    ],
}
