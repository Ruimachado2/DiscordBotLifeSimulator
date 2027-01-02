# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_tomorrows_weather [time_travel/after_time_tomorrows_weather.py]: keep_your_own_weather_diary on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_tomorrows_weather, when "keep_your_own_weather_diary" went well.

EVENT = {
    "id": "then_time_tomorrows_weather",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_tomorrows_weather",
        "option": "keep_your_own_weather_diary",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "On Air, Briefly",
    "description": "**Your weather diary has taught you a thing or two.** The presenter from the radio has lost her voice completely, has heard you keep notes, and has pushed a note asking for help, and a microphone, through your door.",
    "options": [
        {
            "label": "Read the forecast",
            "description": "Deep breath, big smile",
            "critical_success": "You're calm, clear and completely right. The station pays you and asks if you'd ever consider it again.",
            "success": "A tidy forecast. Washing all over town is saved.",
            "mild_success": "You're fine until you say 'drizzle' five times.",
            "mild_failure": "You read your diary's notes about lunch.",
            "failure": "Your voice goes very high and stays there.",
            "critical_failure": "You promise sunshine to the whole town on the morning of the big downpour.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "You write it, she reads it",
            "key": "write_it_she_croaks_it",
            "description": "A backroom job",
            "critical_success": "Your notes are flawless, she whispers them like poetry and splits her fee with you.",
            "success": "Between you, one good forecast.",
            "mild_success": "She can't read one of your words and guesses 'snails'.",
            "mild_failure": "You argue about cloud names.",
            "failure": "Her croak turns 'mild' into 'wild' and there's some panic.",
            "critical_failure": "You hand her last month's page.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Take her some soup",
            "description": "She needs rest, not you",
            "critical_success": "She perks up so much that she gives you her own lucky barometer and a great big hug.",
            "success": "She's very grateful. They play music instead.",
            "mild_success": "She likes the soup, but still hopes you'll do it.",
            "mild_failure": "You chat and she strains what's left of her voice.",
            "failure": "You spill it on her notes.",
            "critical_failure": "You catch whatever she's got.",
            "effects": {"social": "+S"},
            "failure_effects": {"money": "-XS", "stress": "+S"},
            "conduct": "kind",
        },
    ],
}
