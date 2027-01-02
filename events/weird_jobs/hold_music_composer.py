# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_jingle_platform [public_transport/jingle_platform.py]: write_a_jingle_with_a_catchy_hook on a win (in 8 to 20 days)
# --- End of story links ---

# The Hold Music Composer

EVENT = {
    "id": "job_hold_music_composer",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Hold Music Composer",
    "description": (
        "A national gas company has hired you to write its hold music. The instructions are: 'soothing, but not so soothing that people stop calling, and not so annoying that they hang up'.\n\nYou have a keyboard, three days and a cold cup of tea."
    ),
    "options": [
        {
            "label": "Write a gentle lullaby",
            "description": "Calm the callers.",
            "critical_success": "Callers love it so much they stay on the line after being answered. The company wins an award for 'Most Relaxed Complaints'.",
            "success": "The lullaby soothes the line. Complaints fall and you are paid promptly.",
            "mild_success": "The tune is pleasant but a little forgettable. The company says it is 'fine'.",
            "mild_failure": "The lullaby makes a call handler fall asleep. It has to be re-recorded.",
            "failure": "People hang up because the song is too dull. The line is silent in seconds.",
            "critical_failure": "The lullaby is so sleepy that the entire call centre dozes off. Nobody answers anything for an hour.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
        },
        {
            "label": "Write a catchy jingle",
            "key": "write_a_jingle_with_a_catchy_hook",
            "description": "Make it stick.",
            "critical_success": "The tune gets stuck in everyone's heads. People hum it on trains and the company has to buy a second licence.",
            "success": "The jingle is a hit. Callers whistle it and you get a bonus.",
            "mild_success": "The tune is catchy enough, though one caller says it is 'a bit much'.",
            "mild_failure": "The tune is a bit annoying. Three callers complain about being 'jingled at'.",
            "failure": "The jingle gets stuck in the heads of the whole call centre, who beg you to stop.",
            "critical_failure": "The tune gets stuck in a manager's head for a week. He calls you at home, humming.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "job_lift_musician",
                            },
                        ],
                    },
                    "success": "You change your best tune from your lift job. People start singing along on the gas company's phone line.",
                    "mild_success": "The jingle you practised in the lift keeps people on the line. Several ask for the third floor.",
                    "failure": "It turns out your music only works between floors. Callers hang up, feeling they've missed their stop.",
                },
            ],
        },
        {
            "label": "Record pan pipes",
            "description": "It always works.",
            "critical_success": "The pan pipes are exactly what the nation needs. A letter arrives from a customer to say they 'wept at the third verse'.",
            "success": "The pan pipes are moving and a little ridiculous. The company loves it.",
            "mild_success": "It is a bit generic, but nobody complains. The company signs it off.",
            "mild_failure": "The pan pipes whistle a bit. You are told it sounds like a kettle.",
            "failure": "The pan pipes echo too much and the music sounds like a lost sheep.",
            "critical_failure": "You hire a pan-pipe player who misreads the brief and brings a full band. The bill is enormous.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Hide a secret message in the melody",
            "description": "For your own amusement.",
            "critical_success": "Nobody notices, except one caller who decodes it and sends you a thank-you card. You feel like a spy.",
            "success": "The secret message 'WASH YOUR HANDS' goes unnoticed and you feel very naughty.",
            "mild_success": "A few people spot it and think it is a clever joke.",
            "mild_failure": "Somebody posts the secret message online and the company is amused.",
            "failure": "The company decodes it and finds your note: 'THIS JOB IS A BIT ODD'. You get a warning.",
            "critical_failure": "The message is decoded on social media and it turns out to be rude. The company drops you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
    ],
}
