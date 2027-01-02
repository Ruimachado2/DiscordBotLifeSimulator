# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_cheese_cave [weird_jobs/after_job_cheese_cave.py]: sing_them_lullabies on a win (in 2 to 8 days)
#   after_job_cheese_cave_badly [weird_jobs/after_job_cheese_cave_badly.py]: sing_them_lullabies on a loss (in 2 to 8 days)
# --- End of story links ---

# The Cheese Cave Storyteller

EVENT = {
    "id": "job_cheese_cave",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Cheese Cave Storyteller",
    "description": (
        "A dairy deep in the hills has hired you to sit in their cheese cave and tell the "
        "cheeses bedtime stories. The cheesemaker, a stern woman called Gwen, swears it "
        "makes them mature 'with more character'.\n\n"
        "At the back of the cave, behind a rusty gate, sits one very old wheel that "
        "Gwen says must never, ever be touched."
    ),
    "options": [
        {
            "label": "Tell them epic adventures",
            "description": "Dragons, quests, a brave cheddar.",
            "critical_success": "The cheeses mature so beautifully they win a gold medal at the county show. Gwen gives you the medal.",
            "success": "The cheeses develop a rich, heroic flavour. Gwen tastes one and nods, which is a lot from Gwen.",
            "mild_success": "The cheeses like the stories, though the brie keeps falling asleep before the end.",
            "mild_failure": "Your story is too scary. The stilton goes mouldy with fear. Well, mouldier.",
            "failure": "The cheeses hate your plot twist. They sulk and turn sour. Gwen throws a whole shelf away.",
            "critical_failure": "Your adventure is so exciting the cheeses try to leave the cave. You find a wheel of gouda halfway to the motorway.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_cheese_society_treasurer",
                            },
                        ],
                    },
                    "success": "You tell them about the biscuit tin, the nine pounds forty and Gary. The cheeses hang on every word and mature beautifully.",
                    "mild_success": "Tales of the Cheddar Appreciation Society keep most of them awake and improving.",
                    "failure": "You mention you were Treasurer of the Cheddar Appreciation Society. The cheeses know that people who 'appreciate' cheese eat it.",
                },
            ],
        },
        {
            "label": "Sing them lullabies",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "job_professional_apologiser"}],
                        "not_happened": [
                            {
                                "event": "job_professional_apologiser",
                                "option": "apologise_for_yourself_instead",
                            }
                        ],
                    },
                    "success": "'You're the apologiser,' says Gwen. 'About the swan.' The cheeses drift off while she decides to let it go. She says they've never smelt better.",
                    "mild_success": "Gwen recognises you from the swan business and listens at the door, arms folded. The cheeses are calm.",
                    "failure": "'You're that apologiser,' says Gwen, as your singing curdles the milk next door. 'Go on, then. Apologise.'",
                }
            ],
            "description": "Gentle, soothing, slightly off-key.",
            "critical_success": "Your lullabies are so calming the cheeses mature perfectly and so do you. You leave each shift deeply rested.",
            "success": "The cheeses drift into a deep, ripening sleep. Gwen says they've never smelt better.",
            "mild_success": "The cheeses are calm, but the cave's echo makes you sound like a haunted owl.",
            "mild_failure": "You fall asleep before the cheeses. Gwen finds you snoring next to the feta.",
            "failure": "Your singing curdles the milk in the next room. The goats complain.",
            "critical_failure": "The bats in the cave take your singing as a challenge. They sing back. All night. Every night.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "+S"},
        },
        {
            "label": "Read them the dairy's tax return",
            "description": "It's long, it's dry, it's educational.",
            "critical_success": "The cheeses become so wise and dry they're sold as a luxury 'Accountant's Reserve'. Gwen is thrilled.",
            "success": "The cheeses age extra dry and crumbly. They sell well to people who like that sort of thing.",
            "mild_success": "The cheeses age a bit, mostly from boredom. You spot an error in the tax return, which pleases Gwen.",
            "mild_failure": "You bore yourself so badly you lose a whole afternoon staring at a cheddar.",
            "failure": "The cheeses refuse to mature at all. Gwen calls it 'the worst cheese crisis since 1974'.",
            "critical_failure": "The cheeses spot a mistake in the tax return and report Gwen to the authorities. Gwen blames you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "money": "+S"},
        },
        {
            "label": "Taste the forbidden wheel",
            "description": "Just a nibble. What's the worst that can happen?",
            "critical_success": "The ancient cheese is the best thing you have ever eaten. You feel ten years younger and see colours you didn't know existed.",
            "success": "It's sharp, nutty and slightly magical. You feel wonderful, and Gwen never finds out.",
            "mild_success": "It tastes of old socks and history. You keep it down, mostly, and feel strangely wise.",
            "mild_failure": "The cheese tastes of regret and the Iron Age. You're sick behind the goat shed.",
            "failure": "The cheese fights back. You spend a week in bed, sweating and hearing the cheeses whisper.",
            "critical_failure": "Gwen was right. Gwen was always right.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "+M", "happiness": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Ate a cheese that had been aged since the Bronze Age",
        },
    ],
}
