# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_leaflet_rack [waiting_rooms/leaflet_rack.py]: write_your_own_leaflet on a win (in 5 to 14 days)
# --- End of story links ---

# Second Edition

EVENT = {
    "id": "wait_second_edition",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "wait_leaflet_rack",
        "option": "write_your_own_leaflet",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "title": "Second Edition",
    "description": "The receptionist has a gap in the leaflet rack and remembers who wrote the home-made one. She'd like another, by Friday, on a subject of your choice that isn't soup.",
    "options": [
        {
            "label": "'So You're in a Waiting Room'",
            "description": "Write what you know.",
            "critical_success": "It's read aloud in three surgeries. People start arriving early on purpose.",
            "success": "Patients chuckle and the clock seems to go faster.",
            "mild_success": "It's nice, if rather long about the chairs.",
            "mild_failure": "The doctor takes the part about waiting personally.",
            "failure": "It becomes a petition.",
            "critical_failure": "The practice manager reads it, and you are made to wait.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "A leaflet about being kind to yourself",
            "description": "Gentle. No jumping.",
            "critical_success": "A stranger stops you to say it got them through a bad week. You carry that all year.",
            "success": "The rack has to be refilled twice.",
            "mild_success": "It's taken mainly for the drawing of a mug.",
            "mild_failure": "You can't think of anything kind to say and print a blank one.",
            "failure": "It's filed under 'Feet'.",
            "critical_failure": "A typo advises everyone to be kind to your shelf.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you've nothing left to say",
            "description": "Artists need rest.",
            "critical_success": "She respects that so much she frames your first one.",
            "success": "She puts the dentures leaflet in the gap and life goes on.",
            "mild_success": "She looks a little let down and offers you a mint anyway.",
            "mild_failure": "She keeps asking, every single visit.",
            "failure": "Your next appointment is mysteriously at seven in the morning.",
            "critical_failure": "She writes one herself and signs your name.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
