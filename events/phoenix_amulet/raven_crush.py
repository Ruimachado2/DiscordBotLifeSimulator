# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   phoenix_admirer [phoenix_amulet/phoenix_admirer.py]: write_the_raven_a_letter_back on a win (in 3 to 8 days)
# May book:
#   phoenix_raven_wedding [phoenix_amulet/raven_wedding.py]: write_their_love_letter_for_them on a win (in 20 to 60 days)
# --- End of story links ---

# The Raven asked for advice about a crush (phoenix_admirer).

EVENT = {
    "id": "phoenix_raven_crush",
    "title": "The Raven Has News",
    "description": "Another note in purple ink, through the letterbox. 'I AM FORTY-THREE AND I LIKE SOMEONE,' it begins, getting straight to the point. 'They work at the bakery. They said good morning. WHAT DOES IT MEAN. Yours in darkness, The Raven.'",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "after": {
        "event": "phoenix_admirer",
        "option": "write_the_raven_a_letter_back",
        "outcome": "win",
        "in_days": [
            3,
            8,
        ],
    },
    "options": [
        {
            "label": "Teach them what to do",
            "key": "coach_them_through_it",
            "description": "Lesson one: no capes.",
            "critical_success": "It goes so well that The Raven gives up crime for good and sends you everything they ever stole, mostly spoons, some of them silver.",
            "success": "They manage a whole sentence at the bakery. You get a very dark thank-you cake.",
            "mild_success": "They say 'good morning' back, loudly, and run.",
            "mild_failure": "They try your advice in the wrong order and compliment a loaf.",
            "failure": "They blame you, in eleven pages.",
            "critical_failure": "The baker was also after your amulet, and now they're a team with a ladder.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Write their love letter for them",
            "description": "In a slightly less purple ink.",
            "critical_success": "The baker cries over it, frames it and gives you free bread. The Raven calls you 'the only one who is darker than me'.",
            "success": "It works. Free rolls on Fridays.",
            "mild_success": "The baker likes it and asks who really wrote it.",
            "mild_failure": "The baker thinks it's a ransom note.",
            "failure": "The Raven adds little hearts to every word and it becomes unreadable.",
            "critical_failure": "The baker falls for your handwriting. The Raven sees. There is rustling in your flower bed all night.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Stay out of it",
            "description": "Solving burglars' love problems isn't your job.",
            "critical_success": "Left alone, they sort it out themselves and invite you to the wedding.",
            "success": "The notes stop. Peace.",
            "mild_success": "The notes slow down to two a week.",
            "mild_failure": "They push a poem through the letterbox at three in the morning.",
            "failure": "They read you the poem through the letterbox.",
            "critical_failure": "They move into your flower bed to sulk.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
