# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_twilight_thermostat [twilight/after_twilight_thermostat.py]: put_your_foot_down on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Grown-up children fuss over a frail parent.

EVENT = {
    "id": "twilight_thermostat",
    "title": "The Thermostat",
    "description": "Your grown-up children have come round. They are worried and can't agree on anything. One has turned the heating right up to 'greenhouse'. Another is turning it down.",
    "stages": ["senior"],
    "weight": 3,
    "conditions": {
        "children": {
            "min": 2,
        },
        "age": {
            "min": 68,
        },
    },
    "options": [
        {
            "label": "Put your foot down",
            "description": "It's your thermostat.",
            "critical_failure": "You're outvoted and given a blanket.",
            "failure": "They talk about you in the kitchen.",
            "mild_failure": "You win until they leave the room.",
            "mild_success": "You set it where you like it.",
            "success": "They back off, rather impressed.",
            "critical_success": "They remember exactly who brought them up, and make you tea.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Let them fuss",
            "description": "It's quite nice, really.",
            "critical_failure": "They label everything you own.",
            "failure": "You're too hot, then too cold, then tired.",
            "mild_failure": "You nod through a talk about stair rails.",
            "mild_success": "A pleasant, noisy afternoon.",
            "success": "You're fed, warmed and thoroughly loved.",
            "critical_success": "Nobody argues for a whole hour. A family record.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "health": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
