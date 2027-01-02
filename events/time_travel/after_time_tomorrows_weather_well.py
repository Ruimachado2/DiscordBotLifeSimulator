# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_tomorrows_weather [time_travel/tomorrows_weather.py]: plan_around_the_forecast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_tomorrows_weather, when "plan_around_the_forecast" went well.

EVENT = {
    "id": "after_time_tomorrows_weather_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_tomorrows_weather",
        "option": "plan_around_the_forecast",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Street's Own Forecaster",
    "description": "You planned round a forecast from the future and came out looking very wise. Now **the neighbours want to know what next week holds**. There's a street party to plan, and three of them are at the door with a diary.\n\nThe radio has been entirely ordinary since.",
    "options": [
        {
            "label": "Tell the truth",
            "key": "come_clean",
            "description": "It was a lost forecast.",
            "critical_success": "They believe you completely, and take turns listening with you, with cake. It's lovely.",
            "success": "They're a bit disappointed but stay for a cup of tea.",
            "mild_success": "They believe half of it.",
            "mild_failure": "They think you're keeping the good days to yourself.",
            "failure": "One asks why you didn't share it at the time.",
            "critical_failure": "The whole street decides you're a liar and holds the party without you.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Guess, with confidence",
            "description": "Point at a cloud and nod.",
            "critical_success": "You name the day, it's glorious, and you're hailed as a marvel. There's a collection for you.",
            "success": "It stays dry. Your reputation grows.",
            "mild_success": "It drizzles only on one end of the street.",
            "mild_failure": "It's grey. You say you meant grey.",
            "failure": "It pours on the sausages.",
            "critical_failure": "A hailstorm flattens the gazebo you told them not to bother anchoring. You're buying them a new one.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
            "money_lost": {"critical_failure": -160},
        },
        {
            "label": "Learn to read the sky",
            "description": "Do it the old way.",
            "critical_success": "It turns out you're a natural. Seaweed, pine cones and knees: you get it all.",
            "success": "You pick up the basics, and they're rather useful.",
            "mild_success": "You can now predict rain that has already started.",
            "mild_failure": "Your pine cone disagrees with your seaweed.",
            "failure": "You stand out watching clouds and catch a chill.",
            "critical_failure": "You declare a drought the morning of the great flood.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
