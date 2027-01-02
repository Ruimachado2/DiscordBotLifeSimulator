# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_brenda_returns [swimming_baths/brenda_returns.py]: challenge_her_for_it on a win (in 4 to 10 days)
# --- End of story links ---

# Follows beating Brenda to the noodle, or as good as.

EVENT = {
    "id": "swim_brendas_pupil",
    "stages": ["adult", "senior"],
    "title": "A New Face on Tuesday",
    "description": "It's Tuesday, half six, and some of the class is yours now. There's a new one at the shallow end in a flowered hat, arms folded. It's Brenda. 'Don't mind me,' says Brenda.",
    "after": {
        "event": "swim_brenda_returns",
        "option": "challenge_her_for_it",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "options": [
        {
            "label": "Treat her like anyone else",
            "description": "Nobody leaves. No favourites.",
            "critical_success": "You correct her Jolly Frog. The pool holds its breath. She does it again, properly, and beams all the way home.",
            "success": "She does as she's told and complains throughout, which you now know is praise.",
            "mild_success": "She does the arms and declines the legs.",
            "mild_failure": "She points out, gently, that you've missed a verse.",
            "failure": "She takes over halfway through without appearing to notice.",
            "critical_failure": "You tell her to keep up. The whole class turns round, slowly, with floats.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make it extra hard",
            "description": "She has a new hip. Let's see it.",
            "critical_success": "Nobody can lift their arms afterwards. Brenda calls it the finest cruelty she has seen since 1988.",
            "success": "A ferocious hour. She nods once, from a very red face.",
            "mild_success": "Everyone survives. You mostly do too.",
            "mild_failure": "She keeps up easily and hums.",
            "failure": "You are the first to need the side.",
            "critical_failure": "You cramp in the deep end and Brenda tows you in with the noodle.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Ask her to lead one song",
            "description": "For old times.",
            "critical_success": "Twelve pensioners sing in four parts while treading water. She squeezes your arm and says nothing for a long time.",
            "success": "She pretends to think about it for one second and is in front before you finish.",
            "mild_success": "She leads one song, and then five more.",
            "mild_failure": "She says she couldn't possibly, and waits to be asked again.",
            "failure": "She picks a song with no end.",
            "critical_failure": "The class follows her out to the cafe and you're left with the floats.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "social": "+S"},
        },
    ],
}
