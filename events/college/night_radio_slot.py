# The Three A.M. Radio Slot

EVENT = {
    "id": "college_night_radio_slot",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Three A.M. Radio Slot",
    "description": (
        "The student radio station has given you the only slot nobody wanted: "
        "3 a.m. on a Wednesday. The audience is, they think, two insomniacs "
        "and a night porter called Dennis.\n\n"
        "You have a microphone, a stack of records and no idea what to say."
    ),
    "options": [
        {
            "label": "Play requests",
            "description": "Ask Dennis what he wants.",
            "critical_success": "Dennis rings in with a song for his late wife, and you play it. By dawn the switchboard is lit up with listeners.",
            "success": "Dennis asks for a polka. You play it. Three more people ring in.",
            "mild_success": "Dennis asks for 'something calming'. You play whale noises, and he approves.",
            "mild_failure": "Nobody rings. Dennis has gone to bed.",
            "failure": "The only request is for you to turn it down. It is from your own halls.",
            "critical_failure": "You play the wrong track, a full forty minutes of ringtone, and no one tells you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rebel_garage_band"}],
                        "not_happened": [
                            {"event": "rebel_garage_band", "option": "cancel_the_gig"}
                        ],
                    },
                    "success": "Dennis asks for Grievous Toast. You still have the tape. Three more people ring in to ask what on earth it is.",
                    "mild_success": "Somebody requests your old band. You play thirty seconds, which is the good bit.",
                    "failure": "The only request is for you never to play Grievous Toast again. It is from your own flat.",
                }
            ],
        },
        {
            "label": "Read your own poetry",
            "description": "Nobody's listening anyway.",
            "critical_success": "The poems are moving, the night is quiet, and a listener calls it 'the best thing on the air'.",
            "success": "A decent reading. Someone sends a kind text.",
            "mild_success": "Two poems go well, and the third is about a stapler.",
            "mild_failure": "You read your whole notebook, including a section marked 'private'.",
            "failure": "A producer quietly mutes your microphone for the last half hour.",
            "critical_failure": "The 'private' poem is about your lecturer. Somebody at the station knows him.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "mood_heartbroken",
                        ],
                    },
                    "success": "Every word is about a certain person, and at 3 a.m. that's exactly what's wanted. Dennis the night porter sends a tissue emoji.",
                    "mild_success": "Heartbreak poetry. Dennis asks if you're all right.",
                    "failure": "You read the same name eleven times before a producer mutes you.",
                },
            ],
        },
        {
            "label": "Fill the slot with silence",
            "description": "A bold artistic choice.",
            "critical_success": "The silence is called 'brave' and 'a statement'. A newspaper column is written about it.",
            "success": "A long, calm silence. Listeners say they had the best sleep of the term.",
            "mild_success": "People think the station has broken. A few ring in, mildly worried.",
            "mild_failure": "The silence is interrupted by your own stomach, live.",
            "failure": "The silence is long, and the station's emergency tone starts up instead.",
            "critical_failure": "The silence causes an alarm. Someone arrives to check on you and lectures you for an hour.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "social": "-XS"},
        },
        {
            "label": "Stream a live quiz",
            "description": "Interactive radio.",
            "critical_success": "The quiz catches on. A dozen listeners join, and a prize of one biscuit is awarded, live.",
            "success": "A small but spirited quiz. Dennis wins and is thrilled.",
            "mild_success": "The questions are too hard, and so you answer them yourself.",
            "mild_failure": "Your questions have no answers, because you forgot to write them.",
            "failure": "A listener contests the answers and refuses to be calmed.",
            "critical_failure": "The quiz has two winners and a loser, and all three phone the station to complain.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
