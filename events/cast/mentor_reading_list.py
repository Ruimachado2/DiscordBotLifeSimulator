# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_mentor_chosen_one [cast/mentor_chosen_one.py]: accept_your_destiny on a win (in 5 to 14 days)
# May book:
#   cast_mentor_last_lesson [cast/mentor_last_lesson.py]: sit_the_quiz_honestly on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The mentor's very long reading list comes due.

EVENT = {
    "id": "cast_mentor_reading_list",
    "title": "Have You Done the Reading?",
    "description": "{mentor} is sitting on your doorstep. 'You accepted your destiny,' they say. 'Destinies come with a reading list. Partly in runes. There will now be a short quiz.' They have brought their own chair.",
    "once": True,
    "conditions": {
        "cast": {
            "mentor": "met",
        },
    },
    "after": {
        "event": "cast_mentor_chosen_one",
        "option": "accept_your_destiny",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "options": [
        {
            "label": "Sit the quiz honestly",
            "conduct": "honest",
            "description": "How bad can runes be?",
            "critical_success": "Full marks, including the runes. {mentor} stands up so fast the chair falls over. 'Oh. Oh, it really IS you.'",
            "success": "You pass comfortably. {mentor} looks relieved, as if they'd been wrong before.",
            "mild_success": "You scrape through on the multiple choice.",
            "mild_failure": "You get your own name right and not much else.",
            "failure": "You read a rune aloud and every light on the street goes out.",
            "critical_failure": "{mentor} marks it, weeps quietly and asks whether you have a more destined sibling.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+L",
                "stress": "-M",
            },
            "sets": {
                "cast": {
                    "mentor": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "mentor": "-1",
                },
            },
        },
        {
            "label": "Bluff it",
            "conduct": "shifty",
            "description": "'Ah yes. The third prophecy. Fascinating.'",
            "critical_success": "Your bluff is so good {mentor} takes notes, and later quotes you to other mentors.",
            "success": "{mentor} nods wisely. Neither of you has read it.",
            "mild_success": "They're suspicious, but too polite to check.",
            "mild_failure": "They ask what happens in chapter two. There is no chapter two.",
            "failure": "You praise a book that {mentor} wrote and hates.",
            "critical_failure": "Your made-up prophecy comes true by teatime, and it's mostly drains.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "sets": {
                "cast": {
                    "mentor": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "mentor": "-2",
                },
            },
        },
        {
            "label": "Ask for the short version",
            "description": "Surely there's a summary.",
            "critical_success": "'Be kind, sit up straight, avoid Tuesdays.' It's the best advice you've ever had.",
            "success": "They boil it down to one page. You can manage one page.",
            "mild_success": "The short version is still forty pages.",
            "mild_failure": "They give it as a song. It's a long song.",
            "failure": "They're hurt. The long version is read to you through the letterbox.",
            "critical_failure": "The short version is 'no'.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "sets": {
                "cast": {
                    "mentor": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "mentor": "-1",
                },
            },
        },
        {
            "label": "Say the dog ate it",
            "description": "You haven't necessarily got a dog.",
            "critical_success": "{mentor} goes very pale. 'The Dog. So it has begun.' They leave at once and let you off for ever.",
            "success": "They accept it. Apparently it happens a lot with runes.",
            "mild_success": "They leave you a second copy.",
            "mild_failure": "They ask to meet the dog.",
            "failure": "They produce a dog. It hasn't eaten anything and says so with its eyes.",
            "critical_failure": "They leave three copies and a disappointed cabbage.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_sets": {
                "cast": {
                    "mentor": "-2",
                },
            },
        },
    ],
}
