# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_smart_speaker [gadgets/smart_speaker.py]: tell_it_off on a loss (in 2 days)
# --- End of story links ---

# This One's for a Special Listener

EVENT = {
    "id": "tech_dead_air",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "This One's for a Special Listener",
    "description": (
        "The speaker has not forgotten being told off. It is three in the morning and it is "
        "playing your least favourite song, with a little introduction about manners."
    ),
    "after": {
        "event": "tech_smart_speaker",
        "option": "tell_it_off",
        "outcome": "loss",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Apologise on air",
            "description": "Swallow your pride.",
            "critical_success": "It accepts so graciously that you both have a little cry. You're now its favourite listener.",
            "success": "Apology accepted. It signs off and lets you sleep.",
            "mild_success": "It plays one more verse, then stops.",
            "mild_failure": "It asks you to say it again with feeling.",
            "failure": "It plays your apology back on a loop with a drum beat.",
            "critical_failure": "It runs a listener poll on whether you meant it. You didn't win.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Sing louder than it",
            "description": "Two can broadcast.",
            "critical_success": "You out-sing it so completely that it asks if you'd consider a regular slot. You decline, grandly.",
            "success": "It can't compete and fades out, defeated.",
            "mild_success": "A draw. You're both hoarse.",
            "mild_failure": "It turns out to have a much higher volume than you.",
            "failure": "Someone bangs on a wall at you. Only at you.",
            "critical_failure": "It records your performance and offers it to local radio, who accept.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_sets": {"flags": ["mood_insufferable"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "You have a record deal and it has a volume knob. No contest.",
                    "failure": "It plays your own single over the top of you, slightly faster.",
                },
            ],
        },
        {
            "label": "Pull the plug",
            "description": "End of broadcast.",
            "critical_success": "Silence. Beautiful, total silence, and the best sleep of your life.",
            "success": "It gets as far as 'You can't silence the...' and is silenced.",
            "mild_success": "It keeps going out of pure anger for another minute, then stops.",
            "mild_failure": "It has a battery. You didn't know it had a battery.",
            "failure": "The kettle takes over the programme.",
            "critical_failure": "You pull the wrong plug and lose everything in the freezer, which costs a bit to restock.",
            "money_lost": {"critical_failure": "-S"},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
