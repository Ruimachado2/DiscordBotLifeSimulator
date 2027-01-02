# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_mentor_reading_list [cast/mentor_reading_list.py]: sit_the_quiz_honestly on a win (in 8 to 20 days)
# --- End of story links ---

# Part three of the mentor's story: the reading list was passed.

EVENT = {
    "id": "cast_mentor_last_lesson",
    "title": "The Final Lesson",
    "description": "{mentor} is waiting by the bus stop again, in the fog that is only there. 'You passed the quiz,' they say. 'Nobody has ever passed the quiz. I hadn't planned anything after it.'\n\nThey have brought the chair.",
    "once": True,
    "conditions": {"cast": {"mentor": "met"}},
    "after": {
        "event": "cast_mentor_reading_list",
        "option": "sit_the_quiz_honestly",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "options": [
        {
            "label": "Ask what the destiny actually is",
            "description": "You've done the reading. You're owed.",
            "critical_success": "{mentor} tells you. It takes all night and it's lovely, and it involves being kind to one particular person on a particular Thursday. You'll be ready.",
            "success": "'Honestly? Something with a gate,' says {mentor}. 'Keep an eye out for gates.' You feel oddly prepared.",
            "mild_success": "They know the first half. It's enough to be going on with.",
            "mild_failure": "They check the notebook. The page has had tea on it.",
            "failure": "'I was hoping you'd know,' says {mentor}. You sit in silence until the last bus.",
            "critical_failure": "{mentor} reads it out, goes pale, and suggests you both pretend they didn't.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
            "sets": {"cast": {"mentor": "+1"}},
        },
        {
            "label": "Offer to teach them something",
            "description": "It's your turn.",
            "critical_success": "You teach {mentor} to sit quietly and enjoy a chip. They weep. 'Forty years,' they say. 'Forty years of runes.'",
            "success": "{mentor} takes notes, in runes, about how to use a washing machine.",
            "mild_success": "They try hard. They are not a natural.",
            "mild_failure": "They correct you on your own subject, twice.",
            "failure": "They are offended, and say the pupil never teaches. The pupil disagrees.",
            "critical_failure": "You teach them to text. You now get forty prophecies a day.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"mentor": "+2"}},
            "failure_sets": {"cast": {"mentor": "-1"}},
        },
        {
            "label": "Share a flask and watch the buses",
            "description": "Destiny can wait for the 42.",
            "critical_success": "Three buses go by and neither of you says a word. It's the best lesson yet, and {mentor} says so.",
            "success": "A good, quiet hour. {mentor} seems relieved not to have to be wise.",
            "mild_success": "The tea is too strong but the company is fine.",
            "mild_failure": "{mentor} fills the quiet with a ballad about the old ways.",
            "failure": "You miss your bus. {mentor} calls this a sign, and is unhelpful about which.",
            "critical_failure": "The fog takes the chair. {mentor} blames you.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
