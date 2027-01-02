# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_tomorrows_weather [time_travel/after_time_tomorrows_weather.py]: plan_around_the_forecast on a loss (in 2 to 8 days)
#   after_time_tomorrows_weather_well [time_travel/after_time_tomorrows_weather_well.py]: plan_around_the_forecast on a win (in 2 to 8 days)
# --- End of story links ---

# Tomorrow's Weather

EVENT = {
    "id": "time_tomorrows_weather",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Tomorrow's Weather",
    "description": (
        "A weather forecast comes on the radio. It is perfectly normal "
        "except that it says 'Today will be sunny' about a day that is "
        "clearly not today.\n\n"
        "The presenter then adds, apologetically, that the forecast is "
        "from next Thursday and has got very lost."
    ),
    "options": [
        {
            "label": "Plan around the forecast",
            "description": "Trust the voice.",
            "critical_success": "The forecast is exactly right. You pick the only sunny day for a picnic, and the weather is so perfect that strangers ask how you knew.",
            "success": "You dodge the rain on Thursday by an hour and feel like a weather wizard in a raincoat.",
            "mild_success": "The forecast is mostly right, give or take a cloud. You stay dry, just.",
            "mild_failure": "It said sun and you wore shorts. There was a short but very cold hail.",
            "failure": "The forecast was for a different Thursday. You get soaked, with a neat umbrella unopened in your bag.",
            "critical_failure": "The forecast turned out to be for the next-but-one Thursday and a dozen other places too. You get drenched twice.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "time_stale_newspaper", "option": "read_the_whole_thing"}
                        ]
                    },
                    "success": "You check it against what you remember of next week's newspaper. They agree. You feel like a weather wizard in a raincoat.",
                    "failure": "The newspaper said one thing and the radio another. You trusted the radio and got soaked.",
                },
            ],
        },
        {
            "label": "Ring the radio station",
            "description": "Someone should be told.",
            "critical_success": "The presenter is delighted to speak to you, reads out your name and thanks you for 'bravely connecting across the week'. You are a local celebrity for a day.",
            "success": "A kind producer says they will pass it along and sends you a mug.",
            "mild_success": "You wait on hold for twenty minutes listening to a song from next month. It is quite good.",
            "mild_failure": "You get through to a man who says 'everyone is calling about that'. He hangs up.",
            "failure": "You are put through to the wrong department and talk to a very confused plumber.",
            "critical_failure": "You get on air by mistake and say 'hello, it is a bit of a mess' to about nine thousand people.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS", "happiness": "+XS"},
        },
        {
            "label": "Switch off the radio and look out of the window",
            "description": "See for yourself.",
            "critical_success": "The sky outside is exactly as lovely as the radio said, and you spend the day in the garden without a care.",
            "success": "You watch the clouds a while and feel a deep sense of calm. The radio stays off.",
            "mild_success": "The weather outside is vaguely the same as before. You make tea, which helps.",
            "mild_failure": "It starts to rain at once. You decide the radio was probably right about something.",
            "failure": "You get so absorbed by the clouds that you are late for everything.",
            "critical_failure": "The window sticks half open and a gust takes your papers down the road. They are never seen again.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Record it for later",
            "description": "In case it is useful.",
            "critical_success": "You record a whole week of forecasts and win a small bet at the pub on every single day of it. Your friends call you the Weather Machine.",
            "success": "The recordings help you pick a good washing day and a better Saturday.",
            "mild_success": "You catch most of it and it is useful on one day, which is something.",
            "mild_failure": "The recording is mostly static and a man humming a tune. You cannot tell if it is tomorrow.",
            "failure": "You record over it by accident with the football results.",
            "critical_failure": "The recording shows a forecast of 'light fluff', which turns out to be your own hair. Nobody understands you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+S", "social": "+XS"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
