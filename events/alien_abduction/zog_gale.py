# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_sea_area [alien_abduction/sea_area.py]: take_the_job_seriously on a big win (in 5 to 14 days)
# --- End of story links ---

# Gale Warning, Zog

EVENT = {
    "id": "alien_zog_gale",
    "title": "Gale Warning, Zog",
    "description": "The weather dial for Sea Area Zog, which you now read so well, has fallen off its hook. Small grey sailors are on the phone. A storm is coming.",
    "after": {
        "event": "alien_sea_area",
        "option": "take_the_job_seriously",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Sound the warning",
            "description": "Loudly, in the proper order.",
            "critical_success": "Every boat gets home. They name the storm after your kettle and send a handsome gift.",
            "success": "Your warning is calm, clear and in time.",
            "mild_success": "Most of them hear it.",
            "mild_failure": "You start with how far you can see and run out of night before you finish.",
            "failure": "You warn the wrong sea.",
            "critical_failure": "You read out your shopping list in a grave voice. They're still sheltering from 'eggs'.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Go up and have a look",
            "description": "Through the roof window, in a raincoat.",
            "critical_success": "You spot it early: it's a very large tea cloth, drifting. You're hailed as a hero.",
            "success": "You see the sudden storm coming and warn everyone.",
            "mild_success": "You see mostly your own gutter.",
            "mild_failure": "The wind takes your sailor's rain hat.",
            "failure": "You get stuck in the roof window until the sea is at its highest.",
            "critical_failure": "You slide down the roof, miss the rain barrel and land on the patio. A very small sailor salutes.",
            "deadly": "Slid off the roof in a gale, looking for very small aliens",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Say 'Good, becoming good'",
            "description": "And hope.",
            "critical_success": "It blows itself out on the spot. Nobody has ever forecast like it.",
            "success": "The storm turns politely aside.",
            "mild_success": "A bit of drizzle. You get away with it.",
            "mild_failure": "They ask if you're sure.",
            "failure": "It was not good. There are more letters.",
            "critical_failure": "A fleet of very wet, very small sailors wants a word on your doorstep.",
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
        },
    ],
}
