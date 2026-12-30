# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_cold_bucket_craze [fitness/after_fitness_cold_bucket_craze.py]: organise_a_team_bucket_day on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Cold Bucket Craze

EVENT = {
    "id": "fitness_cold_bucket_craze",
    "conditions": {"flags": ["has_job"]},
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Cold Bucket",
    "description": (
        "Everyone at work has started taking an ice-cold bucket shower every morning. "
        "They say it has changed their lives. They say it with very blue lips.\n\n"
        "Someone has left an empty bucket on your desk with a sticky note: 'Your turn.'"
    ),
    "options": [
        {
            "label": "Do the bucket over your head",
            "description": "Brave, wet and brief.",
            "critical_success": "The cold hits like a trumpet and you come out roaring. You feel unstoppable, and fifteen colleagues give you a standing ovation.",
            "success": "You gasp, shout and then feel fantastic. The whole day is brighter and your skin glows.",
            "mild_success": "A dreadful minute, followed by a nice warm towel. You feel more awake than usual.",
            "mild_failure": "You pour half of it down your sleeve and spend the day damp and puzzled.",
            "failure": "The bucket slips, the water goes everywhere and so do you. The office floor and your pride are both soaked.",
            "critical_failure": "You gasp so hard you swallow a mouthful, then sneeze, then flood the stationery cupboard. The manager is not impressed.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"health": 1, "stress": -1},
            "effects": {"fitness": "+S", "happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "swim_out_to_the_buoy_with_them",
                            }
                        ]
                    },
                    "success": "You've been in the sea at dawn with the Grey Bobbles. A bucket is practically a warm bath. You feel fantastic.",
                    "mild_success": "'Call that cold?' you say, in a Grey Bobble voice, and then find that it is.",
                    "failure": "The sea never made you drop it. The bucket slips, and the office floor and your pride are both soaked.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "fitness_new_year_dip", "option": "dip_in_up_to_your_knees"}
                        ]
                    },
                    "success": "You've been in the sea at dawn with the Grey Bobbles. A bucket is practically a warm bath. You feel fantastic.",
                    "mild_success": "'Call that cold?' you say, in a Grey Bobble voice, and then find that it is.",
                    "failure": "The sea never made you drop it. The bucket slips, and the office floor and your pride are both soaked.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "carry_the_forever_warm_pebble_into_the_water",
                            }
                        ]
                    },
                    "success": "You've been in the sea at dawn with the Grey Bobbles. A bucket is practically a warm bath. You feel fantastic.",
                    "mild_success": "'Call that cold?' you say, in a Grey Bobble voice, and then find that it is.",
                    "failure": "The sea never made you drop it. The bucket slips, and the office floor and your pride are both soaked.",
                },
            ],
        },
        {
            "label": "Start with a cup",
            "description": "A very small bucket.",
            "critical_success": "The cup is perfect. You feel awake, the colleagues think you're a genius and you start a cup-based movement.",
            "success": "A cold splash, a small shriek and a surprisingly good day. You are proud of a modest start.",
            "mild_success": "It is cold, and it is a cup. You declare it a win, and no one argues.",
            "mild_failure": "You pour it on the keyboard and the keyboard stops talking to you.",
            "failure": "You miss yourself completely and soak the plant. The plant looks at you.",
            "critical_failure": "The cup goes into the printer, which then prints your own face in a very strange colour.",
            "performance_lost": {"critical_failure": "-M", "mild_failure": "-XS"},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Organise a team bucket day",
            "description": "Strength in numbers. And wet jumpers.",
            "critical_success": "The whole office joins in, a photo makes the local paper and your boss declares it a 'wellness event' and gives you a budget.",
            "success": "A noisy, wet and highly happy morning. Everyone remembers the day with fondness.",
            "mild_success": "A few join in, a few watch and a few film. It is a pretty good turnout.",
            "mild_failure": "Half the team forgets and the other half brings the wrong buckets. It ends with a lot of mops.",
            "failure": "A rumour starts that it is a mandatory event. HR sends an email that is, frankly, quite long.",
            "critical_failure": "A bucket empties through the ceiling into the accounts department. Accounts will remember.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+S"},
        },
        {
            "label": "Hide the bucket in the stationery cupboard",
            "description": "Nobody will ask.",
            "critical_success": "The bucket vanishes, and so does the craze. You are quietly thanked by three colleagues who were secretly terrified.",
            "success": "No one notices. You have a warm cup of tea and a peaceful morning.",
            "mild_success": "Someone notices but says nothing. You nod at each other like spies.",
            "mild_failure": "The cleaner finds it and fills it with mop water, then leaves it back on your desk.",
            "failure": "The bucket is found and a bigger, colder one arrives on your desk with a new note.",
            "critical_failure": "The bucket is found by the manager, who loved the idea and has just ordered forty.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
