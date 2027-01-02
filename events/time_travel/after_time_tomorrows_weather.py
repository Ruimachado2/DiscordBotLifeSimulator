# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_tomorrows_weather [time_travel/tomorrows_weather.py]: plan_around_the_forecast on a loss (in 2 to 8 days)
# May book:
#   then_time_tomorrows_weather [time_travel/then_time_tomorrows_weather.py]: keep_your_own_weather_diary on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_tomorrows_weather, when "plan_around_the_forecast" went badly.

EVENT = {
    "id": "after_time_tomorrows_weather",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_tomorrows_weather",
        "option": "plan_around_the_forecast",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Forecast Says Sorry",
    "description": "**You planned around next Thursday's lost forecast and the weather caught you out.** The presenter is back on your radio, sounding dreadful about it, and offering you a correction for the whole week.",
    "options": [
        {
            "label": "Trust it one more time",
            "description": "They did say sorry.",
            "critical_success": "Every word is right. You have the best-timed week of your life.",
            "success": "Dry washing, sunny walk, no surprises.",
            "mild_success": "Right about the sun, silent about the wind.",
            "mild_failure": "It's the correction for a different week.",
            "failure": "You dress for heat and get sleet in the ears.",
            "critical_failure": "The forecast is for Mars, and you pack accordingly.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
        {
            "label": "Keep your own weather diary",
            "description": "Sky first, radio second.",
            "critical_success": "Your notes are so accurate that the radio station rings you for tips.",
            "success": "You learn your clouds, and it's oddly soothing.",
            "mild_success": "You get quite good at spotting rain that's already started.",
            "mild_failure": "Your diary mostly says 'grey'.",
            "failure": "A gull takes your pencil, and drizzle takes the rest.",
            "critical_failure": "You predict sunshine with great confidence during a thunderstorm.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Go out without a plan",
            "description": "Let it rain.",
            "critical_success": "You splash about like a child and come home glowing.",
            "success": "A bit of everything, and none of it bothers you.",
            "mild_success": "You enjoy it until your socks give up.",
            "mild_failure": "You catch a small cold and feel sorry you went.",
            "failure": "Hail finds the one gap in your collar.",
            "critical_failure": "Your umbrella catches a gust nobody forecast and takes you over the hedge, the pier and the horizon. You never did let go.",
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "deadly": "Blown out to sea under their own umbrella",
        },
    ],
}
