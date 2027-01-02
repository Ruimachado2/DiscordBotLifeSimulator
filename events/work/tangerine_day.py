# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_reply_all [work/reply_all.py]: double_down on a win (in 4 to 10 days)
# --- End of story links ---

# The reply-all that became an office in-joke comes back (work_reply_all).

EVENT = {
    "id": "work_tangerine_day",
    "title": "Tangerine Day",
    "description": "Remember 'a haunted tangerine in a gilet'? The whole company does. HR has made it an official Tangerine Day, every year. There is bunting, orange squash and a banner with your name on it.\n\nThe CEO is coming. The gilet has been got out specially.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": ["has_job"],
    },
    "once": True,
    "after": {
        "event": "work_reply_all",
        "option": "double_down",
        "outcome": "win",
        "in_days": [
            4,
            10,
        ],
    },
    "options": [
        {
            "label": "Give the opening speech",
            "description": "It's your email. It's your moment.",
            "critical_success": "The CEO weeps with laughter, announces he has been haunted for years and promotes you to Head of Morale. Nobody has ever been so in charge of being cheerful.",
            "success": "Your speech is a triumph. The CEO applauds and hands you a bonus in a little orange envelope.",
            "mild_success": "The speech goes down well, though only the CEO's mouth is laughing.",
            "mild_failure": "You get a big laugh, then say 'gilet' once too often. The room goes quiet and nervous.",
            "failure": "The CEO stands behind you for the whole speech. You finish it in a whisper.",
            "critical_failure": "You call him a tangerine to his face, into a microphone, on the local radio again.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_reply_all",
                                "option": "double_down",
                                "outcome": "critical_success",
                            }
                        ]
                    },
                    "critical_success": "The CEO weeps with laughter, announces he has been haunted for years and makes you Head of Morale for life. Nobody has ever been so in charge of being cheerful.",
                },
            ],
        },
        {
            "label": "Present him with a new gilet",
            "description": "A peace offering, in navy.",
            "critical_success": "He puts it on at once, looks in a window and cries. 'Thank you,' he says. You have a friend on the board.",
            "success": "He accepts the navy gilet with real dignity. The haunting appears to be over.",
            "mild_success": "He takes it and says he'll wear it 'on a different day'. A diplomatic draw.",
            "mild_failure": "It's two sizes too small. He wears it anyway, to make a point at you.",
            "failure": "He thinks you're saying something about the old one. You are.",
            "critical_failure": "The navy gilet is also haunted. It follows him out of the building.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Take the day off",
            "description": "You've done enough for tangerines.",
            "critical_success": "You miss the whole thing and are voted Tangerine of the Year in your absence. There is a voucher.",
            "success": "A quiet day at home. Somebody texts you photos of the CEO in an orange hat.",
            "mild_success": "A restful day, spoiled only by forty messages asking where you are.",
            "mild_failure": "You go to the shop and the shop assistant says 'you're the tangerine one'.",
            "failure": "The radio does a feature on you while you're trying to nap.",
            "critical_failure": "The whole office arrives at your house to celebrate, with squash.",
            "effects": {
                "stress": "-M",
                "happiness": "+XS",
            },
        },
    ],
}
