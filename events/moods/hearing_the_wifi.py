# You Can Hear the Wi-Fi: only while short-circuited (soggy + electrified).

EVENT = {
    "id": "moods_hearing_the_wifi",
    "title": "You Can Hear the Wi-Fi",
    "description": (
        "Since the incident with the water and the electricity, something has changed. "
        "You can hear the Wi-Fi. It hums in E flat. The neighbour's router is whispering "
        "its password.\n\n"
        "The microwave just said hello."
    ),
    "conditions": {"flags": ["mood_short_circuited"]},
    "weight": 4,
    "options": [
        {
            "label": "Talk back to the microwave",
            "description": "It seems lonely.",
            "critical_success": "The microwave is a genius. It tells you which shares to buy, then reheats your soup perfectly. You've made a friend for life.",
            "success": "You and the microwave have a long chat. It gives you excellent advice about your love life and a perfectly heated pasty.",
            "mild_success": "The microwave is nice, but only talks about soup. You learn a lot about soup.",
            "mild_failure": "The microwave is rude. It says your cooking is 'beneath it' and turns your tea cold out of spite.",
            "failure": "The microwave tells the toaster, the fridge and the kettle what you said. Now none of them work.",
            "critical_failure": "The microwave starts a war in the kitchen. You run away as the machines block the door with the bread bin.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mood_inspired"]},
            "failure_sets": {"flags": ["mood_paranoid"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Your toaster makes the introductions. You and the microwave have a long, warm chat and it gives excellent advice.",
                    "mild_success": "The toaster translates for you, like a good friend, and leaves out the rudest parts.",
                    "failure": "The toaster tries to stick up for you, and now the whole kitchen has taken sides.",
                }
            ],
        },
        {
            "label": "Get free Wi-Fi from everyone",
            "description": "The routers are practically begging.",
            "critical_success": "You hear every password in the street and set up a free café in your front room. It makes money. Lots of it.",
            "success": "You watch films all week on the neighbour's internet and nobody finds out.",
            "mild_success": "You get the neighbour's password, but it's dreadfully slow. You watch one film, in three hours.",
            "mild_failure": "You hear the password wrong and lock the whole street out of the internet for an evening. Nobody knows it was you. Yet.",
            "failure": "The neighbour's router reports you. You didn't know they could do that. The neighbour comes round.",
            "critical_failure": "You accidentally connect to the council's network and reorganise every bin collection in town. Furious letters arrive.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-2"}, "failure": {"neighbours": "-1"}},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "See a doctor",
            "description": "This is probably not normal.",
            "critical_success": "The doctor has seen it before. A cup of tea, a long sleep and a rubber mat for the bed, and the humming stops.",
            "success": "The doctor tuts, touches you to a radiator to let the electricity out and sends you home. By morning the Wi-Fi is quiet.",
            "mild_success": "The doctor isn't sure, but the waiting room's hum calms you down. You feel a bit better.",
            "mild_failure": "The doctor's computer crashes every time you sit down. You're asked to wait outside.",
            "failure": "You set off the hospital's alarms just by walking in. You go home untreated and still humming.",
            "critical_failure": "The body scanner shows the weather forecast instead of your insides. Doctors write about you in a magazine that nobody believes.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "stress": "-S"},
            "sets": {"flags": ["-mood_short_circuited"]},
        },
        {
            "label": "Unplug everything and sit in the dark",
            "description": "Peace and quiet. Electrical quiet.",
            "critical_success": "In the dark you hear nothing at all. It's the best night's sleep of your life, and you wake up completely normal.",
            "success": "A quiet evening by candlelight. The humming fades and you feel calmer than you have in weeks.",
            "mild_success": "It's peaceful, apart from your watch, which you can now hear thinking.",
            "mild_failure": "You trip over a lamp in the dark. And a chair. And the router, which you hear tut.",
            "failure": "The fridge defrosts. The fish fingers are lost. The microwave sulks for a week.",
            "critical_failure": "You knock a candle into the recycling. Nobody is hurt, but the fire brigade want a word about the candles.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
