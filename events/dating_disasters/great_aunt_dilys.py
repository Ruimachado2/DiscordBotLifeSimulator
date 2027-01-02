# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_fake_plus_one [dating_disasters/fake_plus_one.py]: hide_in_the_cloakroom, make_a_run_for_it on a win (in 6 to 15 days)
# May book:
#   date_dilys_present [dating_disasters/dilys_wedding_present.py]: stay_in_character on mild success or high success (in 8 to 20 days)
# --- End of story links ---

# Follows running from the fake wedding (date_fake_plus_one).

EVENT = {
    "id": "date_great_aunt_dilys",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "Dilys Has Found You",
    "description": "You slipped away from that wedding without saying goodbye. Great-Aunt Dilys noticed. She is on your doorstep with a tin of fruit cake, the ring and the look of a woman who has asked at every bus stop in the county.",
    "after": [
        {
            "event": "date_fake_plus_one",
            "option": "make_a_run_for_it",
            "outcome": "win",
            "in_days": [6, 15],
        },
        {
            "event": "date_fake_plus_one",
            "option": "hide_in_the_cloakroom",
            "outcome": "win",
            "in_days": [6, 15],
        },
    ],
    "options": [
        {
            "label": "Tell her the truth",
            "conduct": "honest",
            "description": "Sit her down first.",
            "critical_success": "Dilys says she knew back when the soup was served. She has been hiring fake family for years. You're booked for Christmas, paid.",
            "success": "She takes it very well and leaves you the cake, as you're the nicest liar they've had.",
            "mild_success": "She hears it, nods and leaves. She takes half the cake.",
            "mild_failure": "She doesn't believe a word and thinks it's wedding nerves.",
            "failure": "She cries into the tin. You have to make three pots of tea.",
            "critical_failure": "She tells the family. You receive forty-one disappointed cards.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stay in character",
            "description": "You're a professional now.",
            "critical_success": "You invent a tragic, beautiful break-up. Dilys is so moved she gives you the ring to sell, and the cake. The ring turns out to be worth a great deal.",
            "success": "You have a lovely afternoon being engaged. She goes home happy.",
            "mild_success": "You get through it, though you forget your fiance's name once.",
            "mild_failure": "She wants a date for the wedding. You give her one by accident.",
            "failure": "She spots your lack of photos.",
            "critical_failure": "She moves into the front room to help plan it.",
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+S", "social": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Pretend you're out",
            "conduct": "shifty",
            "description": "Lie flat under the window.",
            "critical_success": "She leaves the cake on the step with a note: 'Good hiding. Keep it up.' It's superb cake.",
            "success": "She waits a while, leaves the cake and goes.",
            "mild_success": "She leaves a note and takes the cake home.",
            "mild_failure": "She can see your feet.",
            "failure": "She sits on the step for three hours, telling your neighbours about the engagement.",
            "critical_failure": "She has a key. You do not ask how.",
            "effects": {"happiness": "+S"},
            "checks": {"stress": -1},
            "failure_effects": {"social": "-S"},
        },
    ],
}
