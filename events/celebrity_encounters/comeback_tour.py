# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_comeback_tour [celebrity_encounters/after_celeb_comeback_tour.py]: do_it_sitting_down on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# An old rock star's comeback.

EVENT = {
    "id": "celeb_comeback_tour",
    "title": "The Comeback Tour",
    "description": "Your record company has rung. They want you to do one more tour. You want to know if the concert halls have somewhere to sit.",
    "stages": ["senior"],
    "weight": 3,
    "conditions": {
        "flags": ["signed_rockstar"],
    },
    "options": [
        {
            "label": "Play the loud songs",
            "key": "play_the_loud_ones",
            "description": "All of them.",
            "critical_failure": "Your hip goes during the solo and takes the drum kit with it.",
            "failure": "You forget the words and the key.",
            "mild_failure": "Two songs, then a lie down.",
            "mild_success": "A good show, with a few creaks from your body.",
            "success": "The crowd goes wild, and you're careful not to hurt yourself.",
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
                "health": -20,
                "stress": 20,
            },
        },
        {
            "label": "Do it sitting down",
            "description": "A small, quiet show.",
            "critical_failure": "You nod off in verse two, live on the radio.",
            "failure": "The chair collapses.",
            "mild_failure": "A quiet night, with coughing.",
            "mild_success": "A warm, gentle set.",
            "success": "They sing every word back to you.",
            "critical_success": "You record the show, and it sells more than anything you made when you were young.",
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
