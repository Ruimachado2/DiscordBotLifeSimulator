# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_writing [song_contest/song_writing.py]: any option (next day)
# Always books:
#   song_costume [song_contest/song_costume.py]: any option (next day)
# --- End of story links ---

# Song contest, part three: the backing singers (song_harmony on a
# success). Leads to song_costume.

EVENT = {
    "id": "song_backing",
    "title": "Four People Who Can Clap",
    "description": "The rules allow up to four backing singers, 'or one large one'.\n\nYou put a card in the newsagent's window. By lunchtime there's a queue, and some of it is damp.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "song_writing",
    },
    "options": [
        {
            "label": "Hire the frog chorus",
            "description": "They only know one word, but they mean it.",
            "critical_success": "Three hundred turn up. The windows hum. The frogs will be telling their many, many children about this.",
            "success": "They come in on the beat, low and enormous. The frogs are honoured to have been asked.",
            "mild_success": "Eleven frogs agree to be four. They come in slightly late, together.",
            "mild_failure": "They're wonderful for a minute, and then it rains and they all wander off.",
            "failure": "They insist on a pond. You can't get a pond on the bus.",
            "critical_failure": "You call one of them a toad. The chorus leaves in single file, and it takes an hour.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_harmony",
                ],
            },
            "standing": {
                "critical_failure": {
                    "frogs": "-1",
                },
                "success": {
                    "frogs": "+1",
                },
                "critical_success": {
                    "frogs": "+2",
                },
            },
        },
        {
            "label": "Ask the lads from the gym",
            "description": "They can cry exactly on cue.",
            "conditions": {
                "flags": [
                    "item_gym",
                ],
            },
            "critical_success": "Big Winston lets out a single tear exactly on the key change, every time. They're calling it the best day of their lives.",
            "success": "Four enormous men, one enormous chord. Tiny Desmond takes the high part.",
            "mild_success": "They hum, and they lift you gently on the last note. That'll do nicely.",
            "mild_failure": "They get the giggles, then the hugs. You leave rehearsal with a sore rib and no harmony.",
            "failure": "They're so touched by verse one that they have never once got to verse two.",
            "critical_failure": "Big Winston reads the lyrics and has to sit down. Then the bench needs to sit down too. They can't sing through it, they're so sorry.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_harmony",
                ],
            },
            "difficulty": "easy",
            "standing": {
                "critical_success": {
                    "gym_chads": "+1",
                },
            },
        },
        {
            "label": "Audition the street",
            "description": "Everybody on it believes they're the good one.",
            "critical_success": "Number 7 to number 13 turn out to have been a singing group for years and never told anyone. The street is very excited.",
            "success": "Under all the arguing is a choir. You find it by asking them to complain together, in harmony.",
            "mild_success": "Four volunteers, three notes. They're keen, and that counts for a lot.",
            "mild_failure": "You find four singers and one feud. The feud is louder.",
            "failure": "They're all sopranos. All of them. Even the man from number 30.",
            "critical_failure": "You say 'thank you, next' to somebody who has your spare key. The whole street hears about it, in four-part harmony.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "song_harmony",
                ],
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Do your own backing",
            "description": "You, a tape recorder and three hats.",
            "critical_success": "The four of you sing so well together that you catch yourself waiting for the others at the bus stop.",
            "success": "You sound like a family that gets on. It's rather lovely.",
            "mild_success": "There are four of you now, and most of you are in tune.",
            "mild_failure": "You get one good harmony, and then record over it with the news.",
            "failure": "You record yourself three times, slightly wrong each time. It sounds like an argument in a lift.",
            "critical_failure": "The tape plays back a voice that isn't yours. It's better than you. It won't do it again.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_harmony",
                ],
            },
        },
    ],
}
