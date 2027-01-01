# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_puddle_inspector [weird_jobs/after_job_puddle_inspector.py]: rate_every_puddle_in_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Puddle Inspector

EVENT = {
    "id": "job_puddle_inspector",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Puddle Inspector",
    "description": (
        "A man in a hi-vis tabard has hired you as a puddle inspector for the day. You have "
        "a clipboard, a ruler and a small flag. Your task is to rate every puddle in the "
        "town centre from one to five splashes.\n\n"
        "The big one outside the chemist has been rated 'unsafe' for three years. "
        "He wants a second opinion."
    ),
    "options": [
        {
            "label": "Measure it properly",
            "description": "Ruler, notebook, rigour.",
            "critical_success": "Your report is so detailed that the council names the puddle after you. There is a plaque, and the plaque is also wet.",
            "success": "The puddle is rated four splashes. The man is delighted and pays you promptly.",
            "mild_success": "You measure it at eleven centimetres deep, which seems about right.",
            "mild_failure": "The ruler floats away. You keep the notes, but they are damp.",
            "failure": "You step in the deep bit, which is exactly what the report was warning about. Your sock is now a sponge.",
            "critical_failure": "You fall into the puddle, which is waist deep, and crack your knee in front of a school trip. They write you a three-splash review.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "standing": {"critical_success": {"council": "+2"}},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Jump in it",
            "description": "For science.",
            "critical_success": "Your jump produces a magnificent fan of water and a rainbow. A small crowd applauds, and a toddler declares you the winner.",
            "success": "Splash. A perfect five. You are soaked and delighted.",
            "mild_success": "A decent splash. You are wet to the knee and quite happy.",
            "mild_failure": "The puddle is shallower than it looked and you jar your ankle. It still counts as a jump.",
            "failure": "You jump, slip and land on your back. A pigeon watches, unmoved.",
            "critical_failure": "A bus drives through the puddle at the exact moment you leap. You are soaked to the neck and the bus driver waves.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "health": "-XS"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["mood_soggy"]},
                    "success": "You were soaked already, so there is nothing to lose. A perfect five, delivered like a professional.",
                    "failure": "You are too waterlogged to jump properly. You flop. A pigeon watches, unmoved.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_one_sided_rain",
                                "option": "dance_in_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A rain dancer of your experience knows a good puddle. It's a magnificent splash.",
                },
            ],
        },
        {
            "label": "Write 'fine' and go home",
            "description": "It's a puddle.",
            "critical_success": "Your one-word report is so confident that the man accepts it and pays in full. You get a free flask of tea.",
            "success": "He reads it, nods and says 'that's the sort of decisive thinking we need'.",
            "mild_success": "He is a bit disappointed, but he pays you anyway.",
            "mild_failure": "He asks for more detail and you give him a little more detail. He stares at it for a long time.",
            "failure": "You are paid half the fee and a note saying 'try harder'.",
            "critical_failure": "The puddle turns out to be a sinkhole. Your report is read out at a council meeting by someone who isn't smiling.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Rate every puddle in town",
            "description": "All of them. Obsessively.",
            "critical_success": "You rate four hundred puddles and publish a pocket guide. It sells out locally and the man cries a little.",
            "success": "You finish the whole town and the man is thrilled with your thoroughness.",
            "mild_success": "You cover about half the town before it dries up and you go home.",
            "mild_failure": "You rate two hundred puddles and then realise some of them were the same one.",
            "failure": "You spend the day walking in circles and your clipboard is soaked through.",
            "critical_failure": "You lose your notes, your flag and your way. A kind passer-by returns you to the chemist at dusk.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
    ],
}
