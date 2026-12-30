# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_comeback_tour [celebrity_encounters/after_celeb_comeback_tour.py]: do_it_sitting_down on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# An old rock star's comeback.

EVENT = {
    "id": "celeb_comeback_tour",
    "title": "The Comeback Tour",
    "description": "The label has rung. They want one more tour. You want to know whether the venues have somewhere to sit.",
    "stages": ["senior"],
    "weight": 3,
    "conditions": {
        "flags": ["signed_rockstar"],
    },
    "options": [
        {
            "label": "Play the loud ones",
            "description": "All of them.",
            "critical_failure": "Your hip goes during the solo and takes the drum kit with it.",
            "failure": "You forget the words and the key.",
            "mild_failure": "Two songs, then a lie down.",
            "mild_success": "A solid, creaky show.",
            "success": "You bring the house down, carefully.",
            "critical_success": "The greatest night of your career, with a stairlift on stage.",
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+L",
                "money": "+M",
            },
            "failure_effects": {
                "health": "-M",
                "stress": "+M",
            },
        },
        {
            "label": "Do it sitting down",
            "description": "An intimate evening.",
            "critical_failure": "You nod off in verse two, live on the radio.",
            "failure": "The chair collapses.",
            "mild_failure": "A quiet night, with coughing.",
            "mild_success": "A warm, gentle set.",
            "success": "They sing every word back to you.",
            "critical_success": "A live record that outsells everything you made young.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
