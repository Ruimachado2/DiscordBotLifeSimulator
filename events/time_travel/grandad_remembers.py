# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_teenage_grandad [time_travel/teenage_grandad.py]: make_sure_he_meets_gran on a win (in 2 to 7 days)
# --- End of story links ---

# Follows getting your teenage grandad back to Gran (time_teenage_grandad): your real grandad remembers.

EVENT = {
    "id": "time_grandad_remembers",
    "title": "Grandad Has Been Waiting to Say This",
    "description": "Sunday dinner. Your grandad, the old one, the normal one, puts down his fork and stares at you. 'When I was sixteen I went somewhere odd,' he says slowly, 'and a kid there kept telling me to talk to a girl in history.' Gran passes the peas and pretends not to listen.",
    "stages": ["teen"],
    "once": True,
    "after": {
        "event": "time_teenage_grandad",
        "outcome": "win",
        "in_days": [2, 7],
        "option": "make_sure_he_meets_gran",
    },
    "options": [
        {
            "label": "Own up",
            "conduct": "honest",
            "description": "It was you. He was wearing flared trousers.",
            "critical_success": "He laughs until he cries, then gives you the watch he bought for his first date. 'You earned that,' he says.",
            "success": "He nods for a long time, shakes your hand and says it was the best advice he ever had.",
            "mild_success": "He believes you, but says you were very bossy.",
            "mild_failure": "He thinks you're teasing him and goes a bit quiet.",
            "failure": "Gran says you're overtired and sends you to bed at seven.",
            "critical_failure": "He remembers the football results you never gave him and won't stop asking for them.",
            "effects": {"happiness": "+L", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Ask what she was like back then",
            "description": "Change the subject towards Gran.",
            "critical_success": "Gran joins in. Two hours of stories, one slow dance in the kitchen and a recipe nobody else has ever been given.",
            "success": "They tell you about the chip shop, the history class and the terrible band. It's lovely.",
            "mild_success": "Gran says he wore flares to a funeral. That's all you get.",
            "mild_failure": "They disagree about who asked whom. It gets a bit cold by pudding.",
            "failure": "Gran brings out the photo album. All of it. There are nine.",
            "critical_failure": "It turns out there was also a Margaret. Nobody should have mentioned Margaret.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "The timeline is delicate enough.",
            "critical_success": "He winks. 'Course not,' he says, and slips you a tenner for your trouble.",
            "success": "He shrugs and goes back to his peas. The universe stays in one piece.",
            "mild_success": "He gives you a hard look, and wrinkles his nose just like you do.",
            "mild_failure": "You deny it so hard you knock over the gravy.",
            "failure": "He finds a photo in the pocket of his old flared trousers. It's him, aged sixteen, and you, waving. You've got this year's phone in your hand.",
            "critical_failure": "He decides you're a ghost and hasn't sat next to you since.",
            "effects": {"stress": "-M", "money": "+XS"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
