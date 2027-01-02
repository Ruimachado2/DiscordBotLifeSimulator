# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_hostel_snorer [travel_mishaps/hostel_snorer.py]: gently_roll_him_over on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_hostel_snorer, when "gently_roll_him_over" went well.

EVENT = {
    "id": "after_travel_hostel_snorer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_hostel_snorer",
        "option": "gently_roll_him_over",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Roller",
    "description": "Ever since **you rolled over the snorer in bed seven** and calmed the dorm, backpackers all over the world have heard of you. A tired hostel warden has written: would you come and do a whole dorm on Friday?",
    "options": [
        {
            "label": "Take the job",
            "description": "Twelve beds, two hands.",
            "critical_success": "A silent night. The warden weeps and pays double.",
            "success": "You roll eleven sleepers with great tact and get your fee.",
            "mild_success": "You roll most of them and get most of the fee.",
            "mild_failure": "One of them wakes and rolls you back.",
            "failure": "You roll someone who wasn't snoring. They're upset.",
            "critical_failure": "You start a chain reaction and twelve backpackers hit the floor like dominoes.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Teach the warden your method",
            "description": "Pass on the gift.",
            "critical_success": "Your pamphlet, 'The Gentle Roll', is a hit in hostels everywhere.",
            "success": "She learns fast and sends you a thank-you hamper.",
            "mild_success": "She gets the hang of the shoulder, not the hip.",
            "mild_failure": "She practises on you, roughly.",
            "failure": "She rolls a sleeper clean out of bed and blames you.",
            "critical_failure": "Your method is banned by an international committee of very tired people.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Politely retire",
            "description": "Stop while you're winning.",
            "critical_success": "Your legend only grows. You sleep twelve hours and dream of applause.",
            "success": "You say no, sleep well and feel wise.",
            "mild_success": "You decline, and worry about them a bit.",
            "mild_failure": "She sends a recording of the snoring to change your mind.",
            "failure": "The snorers hear you refused and are hurt.",
            "critical_failure": "The warden arrives with a mattress and the snorer. They're staying the night.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
