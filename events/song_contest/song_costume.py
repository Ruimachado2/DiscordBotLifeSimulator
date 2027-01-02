# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_backing [song_contest/song_backing.py]: any option (next day)
# Always books:
#   song_green_room [song_contest/song_green_room.py]: any option (next day)
# --- End of story links ---

# Song contest, part four: the outfit (song_costume on a success). Leads
# to song_green_room.

EVENT = {
    "id": "song_costume",
    "title": "Something That Catches the Light",
    "description": "Last year's singer wore a fleece. People still talk about it.\n\nThe stage at the end of the pier has two lights, a smoke machine that belongs to the fire brigade, and a wind machine that is just the wind.\n\nYou need an outfit.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "song_backing",
    },
    "options": [
        {
            "label": "Four hundred sequins and a cape",
            "description": "It weighs as much as a child.",
            "critical_success": "The cape catches the sun and sets a gnome's hat gently smoking. You've never looked better.",
            "success": "You step into the garden and three planes adjust their course. It's perfect.",
            "mild_success": "You glitter from the front. Nobody needs to see the back.",
            "mild_failure": "It's glorious, but you can't sit, turn or fit through the door sideways.",
            "failure": "The cape drops sequins everywhere. You leave a trail of them all the way home, and by the end your cape is bald.",
            "critical_failure": "You've sewn yourself into it. You've also sewn in the sofa. The cape has to be cut off you and the sofa.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "money": "-M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_costume_ready",
                ],
            },
            "money_lost": {"critical_failure": -110},
        },
        {
            "label": "A gown of moulted goose feathers",
            "description": "Freely given. You think.",
            "critical_success": "Forty geese inspect it and one honks, once. You understand you may wear it. You understand you may wear it *once*.",
            "success": "You look as grand as a big storm. A passing goose stops and bows, which never happens.",
            "mild_success": "A quiet, dignified gown with a slight smell of pond.",
            "mild_failure": "It's beautiful until you sneeze. After that it's a cardigan.",
            "failure": "One of the geese recognises an aunt. The gown has to be returned, feather by feather, with an apology.",
            "critical_failure": "Some geese were still using those feathers. They stand across the road all evening, slightly colder than usual, looking.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_costume_ready",
                ],
            },
            "standing": {
                "critical_failure": {
                    "geese": "-2",
                },
                "failure": {
                    "geese": "-1",
                },
                "success": {
                    "geese": "+1",
                },
                "critical_success": {
                    "geese": "+2",
                },
            },
        },
        {
            "label": "The costume that comes off",
            "description": "Tear-away trousers, with a second outfit underneath.",
            "critical_success": "One pull and there's a new outfit. Another, and there's a third you don't remember making.",
            "success": "One pull and you're somebody else. You do it eleven times in the hall.",
            "mild_success": "It needs a hard tug and a bit of a hop, but there's an outfit under there.",
            "mild_failure": "It comes off one leg at a time, over several minutes. You abandon it.",
            "failure": "Both outfits come off. You'll be wearing neither of them to the contest.",
            "critical_failure": "It works perfectly, in the post office, while you're buying the stamps.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "song_costume_ready",
                ],
            },
        },
        {
            "label": "Go as you are",
            "description": "An honest coat.",
            "conduct": "honest",
            "critical_success": "The committee says it's the bravest thing they've ever seen on that stage. It's a coat. They ask who made it.",
            "success": "You press the coat and polish the buttons. You look like the town, on a good day.",
            "mild_success": "You sew one sequin on the front. It's very bold, if you say it is.",
            "mild_failure": "It's a good coat, but under stage lights it's see-through in a way you'd rather not discuss.",
            "failure": "It turns out 'as you are' has gravy on it.",
            "critical_failure": "The dress rehearsal photographer asks you to move, as you're blocking the act.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_costume_ready",
                ],
            },
        },
    ],
}
