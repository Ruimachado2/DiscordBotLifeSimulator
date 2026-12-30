# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_kind_yes [conduct/after_conduct_kind_yes.py]: say_no_to_somebody on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_kind, engine/conduct.py).

EVENT = {
    "id": "conduct_kind_yes",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_kind"]},
    "title": "You Said Yes to Everyone",
    "description": "It's Saturday. You've promised to mind a tortoise, move a piano, taste a soup and **be somebody's uncle**, all at ten o'clock. You can't remember saying no to anybody, ever. It's five to ten and the tortoise is early.",
    "options": [
        {
            "label": "Do all of it, very fast",
            "description": "There's a way. There has to be.",
            "conduct": "kind",
            "critical_success": "You taste the soup on the piano while it's being moved by the tortoise's family, as an uncle. Four people say it was the best Saturday of their lives, and one of them's a tortoise.",
            "success": "You're late for everything, but you get to everything. The soup needed salt, and they were so glad that you said.",
            "mild_success": "You do three of the four. The tortoise lets you off.",
            "mild_failure": "You move the soup and taste the piano. Everyone's too polite to say.",
            "failure": "You drop your corner of the piano. You're a good uncle about it, but it was a good piano.",
            "critical_failure": "The tortoise gets away. It's not even fast. You're found face down in the soup by the nephew, who says that you're the worst uncle he's had this month.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+L", "health": "-S"},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Say no to somebody",
            "description": "It's a small word. People use it all the time.",
            "critical_success": "You practise in the mirror, and then say it, to the piano. They say, 'Oh, right you are.' That's all. You had no idea it was so easy. You have a sit-down.",
            "success": "It comes out as 'nnnyes. No.' They understand. You get an hour to yourself, and you look at a wall. It's wonderful.",
            "mild_success": "You say no, then bring them a cake to make up for it. It takes longer than the piano would have.",
            "mild_failure": "You say no, and they say, 'Are you all right?' and you spend the morning telling them that you're all right.",
            "failure": "You say no and lie awake over it. So do they.",
            "critical_failure": "You say no. There's a gasp in the street. A curtain falls down somewhere. Somebody asks what they've done to upset you, and three people start to cry.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Hide behind the sofa",
            "description": "It's only till Sunday.",
            "conduct": "selfish",
            "critical_success": "You lie there with a biscuit while all four of them find each other on your step. They sort it out between them, and the uncle turns out to be a natural.",
            "success": "Nobody thinks to look behind the sofa. It's lovely down there. You find forty pence.",
            "mild_success": "You're down there all day with the tortoise. It doesn't tell anyone.",
            "mild_failure": "The tortoise finds you. It stands there, looking, until they come.",
            "failure": "They worry, all of them, loudly, through the letterbox. You eat the biscuit very quietly and hate it.",
            "critical_failure": "They call the fire brigade. You're carried out from behind your own sofa, in front of everyone you've ever helped.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
        },
    ],
}
