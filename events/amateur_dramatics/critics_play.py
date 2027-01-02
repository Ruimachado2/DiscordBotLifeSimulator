# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_third_letter [amateur_dramatics/third_letter.py]: invite_him_to_tea on a win (in 6 to 15 days)
# May book:
#   play_critics_premiere [amateur_dramatics/critics_premiere.py]: read_it_through_with_him on a big win (in 8 to 20 days)
# --- End of story links ---

# The Critic Has Written a Play

EVENT = {
    "id": "play_critics_play",
    "title": "The Critic Has Written a Play",
    "description": "Since he came to tea, the critic from the paper has had something on his mind. He is back, holding three hundred pages. He has written a play. He'd like your honest opinion.",
    "after": {
        "event": "play_third_letter",
        "option": "invite_him_to_tea",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Give your honest opinion",
            "conduct": "honest",
            "description": "He asked.",
            "critical_success": "He listens, cuts two hundred pages and it's wonderful. Your name goes on the front.",
            "success": "He takes it well and thanks you.",
            "mild_success": "He agrees with the part about it being long.",
            "mild_failure": "He disagrees, page by page.",
            "failure": "He reviews your opinion.",
            "critical_failure": "He weeps, then writes it all into act two, as a villain with your name.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Say it's a triumph",
            "description": "With a question mark, quietly.",
            "critical_success": "He is so happy that he takes you out for chips and pays.",
            "success": "He is very happy. What he writes in the paper is kind for weeks.",
            "mild_success": "He asks which part.",
            "mild_failure": "He asks which part, and waits.",
            "failure": "He asks you to play all nine parts.",
            "critical_failure": "He prints your praise on the posters, very large.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Read it through with him",
            "description": "All the voices.",
            "critical_success": "By midnight you're both crying with laughter, and it turns out to be a comedy.",
            "success": "A long, good evening, and a much better act one.",
            "mild_success": "You reach page forty.",
            "mild_failure": "He does all the good parts.",
            "failure": "You nod off during a speech about tyres.",
            "critical_failure": "You lose your voice, and he takes that as your verdict.",
            "checks": {"stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
