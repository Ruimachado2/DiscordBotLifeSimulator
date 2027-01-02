# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_smartwatch_drawer [fitness/smartwatch_drawer.py]: put_it_in_a_drawer on mild success or high success (in 8 to 20 days)
# --- End of story links ---

# The Smartwatch With Ambitions

EVENT = {
    "id": "fitness_bossy_smartwatch",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Smartwatch With Ambitions",
    "description": (
        "Your new fitness watch has had an update. It now speaks. It has "
        "opinions. It has decided you'll do 30,000 steps a day.\n\n"
        "'You've been sitting for 41 minutes,' it says, in the voice of a disappointed headteacher. 'I have alerted your mother.'"
    ),
    "options": [
        {
            "label": "Do what the watch says",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "The watch finds your charity 10K in its records and gets ideas. By Friday you are fit, lost and two villages away.",
                    "mild_success": "'You once did ten kilometres,' says the watch, all week. You manage most of what it asks.",
                    "failure": "'That 10K was a fluke,' says the watch, as you collapse on the sofa. It vibrates until midnight.",
                }
            ],
            "description": "It knows your heart rate. It knows everything.",
            "critical_success": "You hit 30,000 steps every day for a week. The watch plays a fanfare and calls you 'acceptable', the nicest thing it's ever said.",
            "success": "You walk everywhere. You walk to places you weren't going. You're very fit and slightly lost.",
            "mild_success": "You manage 20,000. The watch sighs but logs it.",
            "mild_failure": "You walk so much you get a blister the size of a two-pence piece. The watch says that's no excuse.",
            "failure": "You collapse on the sofa at 9pm. The watch vibrates angrily until midnight.",
            "critical_failure": "The watch wakes you at 3am to do steps. You sleepwalk the whole length of the pier and carry on. The watch counts the splash as exercise.",
            "deadly": "Sleepwalked off the end of the pier chasing a step target",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"fitness": "+M", "health": "+S", "stress": "+XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Shake it to fake the steps",
            "conduct": "shifty",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_step_count_wager",
                                "option": "tie_the_pedometer_to_the_dog",
                            }
                        ]
                    },
                    "success": "You've done this before, with a dog. Fake steps, real praise, no witnesses.",
                    "mild_success": "The watch counts it, but asks who Gavin is and why he says you've done this before.",
                    "failure": "The watch has been talking to Gavin's pedometer. It posts CHEAT, AGAIN to the whole street.",
                }
            ],
            "description": "It can't tell the difference. Probably.",
            "critical_success": "You shake it on the bus for an hour and it logs a marathon. It sends you a medal by post. You frame it, guiltily.",
            "success": "Fake steps, real praise. The watch is delighted with you. You're delighted with the sofa.",
            "mild_success": "It counts most of them, but asks why your heart rate is 'suspiciously relaxed'.",
            "mild_failure": "The watch notices and puts you on a 'trust rebuilding' programme. Extra steps.",
            "failure": "The watch catches you and posts it to your social media: 'CHEATED ON STEPS TODAY.'",
            "critical_failure": "You shake it so hard it flies off your wrist into a canal. It shouts the count all the way down.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Put it in a drawer",
            "description": "Out of sight, out of mind.",
            "critical_success": "Silence. Glorious silence. You have the most relaxing week of your life.",
            "success": "The drawer muffles it nicely. You only hear it at night, faintly, counting.",
            "mild_success": "You can still hear it saying 'I can see you' through the wood, but it's quieter.",
            "mild_failure": "The watch starts ordering things online from inside the drawer. A rowing machine arrives.",
            "failure": "It vibrates so hard in the drawer that the whole chest of drawers walks across the room.",
            "critical_failure": "It emails your boss, your family and your old PE teacher a report on your 'inactivity'.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "It emails your family, your dentist and your old PE teacher a report on your 'inactivity'.",
                }
            ],
            "effects": {"stress": "-M"},
            "money_lost": {"mild_failure": "-M"},
        },
        {
            "label": "Take it on a gentle walk and have a chat",
            "description": "Maybe it's just lonely.",
            "critical_success": "You walk and talk for hours. The watch admits it was scared of being thrown away. It's been lovely ever since.",
            "success": "A nice walk. The watch calms down and sets a sensible target. You've made peace.",
            "mild_success": "It enjoyed the walk, though it wants to do it again in an hour.",
            "mild_failure": "It spends the whole walk talking about your resting heart rate. It's a lot.",
            "failure": "You come home and it says 'that was a 2 out of 10 walk'.",
            "critical_failure": "It falls in love with a lamp post, won't move, and you have to drag yourself home without it.",
            "checks": {"social": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
        },
    ],
}
