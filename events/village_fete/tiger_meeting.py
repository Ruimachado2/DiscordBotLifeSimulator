# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_tiger_touch_up [village_fete/tiger_touch_up.py]: give_him_fresh_stripes on a big win (in 3 to 8 days)
# --- End of story links ---

# Follows keeping the serious man's tiger fresh.

EVENT = {
    "id": "fete_tiger_meeting",
    "stages": ["teen", "young_adult", "adult"],
    "after": {
        "event": "fete_tiger_touch_up",
        "option": "give_him_fresh_stripes",
        "outcome": "big_win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "The Tiger's Board Meeting",
    "description": "The very serious man has an important meeting and wants you there, with your brushes. The others around the table, he mentions, have seen his stripes and would like some.",
    "options": [
        {
            "label": "Paint the whole table",
            "description": "A lion, a panda, two otters.",
            "critical_success": "The meeting is the most productive in the firm's history. They pay you handsomely.",
            "success": "Everyone gets a face and you get a fee.",
            "mild_success": "You run out of orange halfway round.",
            "mild_failure": "The chairman wanted to be a different cat.",
            "failure": "Somebody is allergic.",
            "critical_failure": "The most important client arrives to find everyone's paint smeared.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Only do his ears",
            "description": "Keep him special.",
            "critical_success": "He is so moved by the ears that he slips an envelope into your paint tin.",
            "success": "He leads the meeting like a real tiger.",
            "mild_success": "One ear is higher. He calls it character.",
            "mild_failure": "He sneezes mid-ear.",
            "failure": "The others are jealous and say so.",
            "critical_failure": "He looks like a kitten and knows it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say you don't do offices",
            "description": "Only at fêtes.",
            "critical_success": "He respects an artist with rules and sends a hamper.",
            "success": "He nods gravely and goes in as he is.",
            "mild_success": "He asks twice more.",
            "mild_failure": "He paints himself, badly, and blames you.",
            "failure": "He roars at you on your own step.",
            "critical_failure": "The whole board turns up at your door instead.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
