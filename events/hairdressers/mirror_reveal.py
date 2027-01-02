# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_new_salon [hairdressers/new_salon.py]: say_lovely (in 3 to 6 days)
# --- End of story links ---

# The Back of Your Head

EVENT = {
    "id": "hair_mirror_reveal",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Back of Your Head",
    "description": "The barber holds up the little mirror to show you the back. It is not good. They are waiting, proudly.",
    "options": [
        {
            "label": "Say it's lovely",
            "description": "Nod. Smile. Run.",
            "key": "say_lovely",
            "critical_success": "You say it so convincingly that they frame a photo of it. On the second look, it really is lovely.",
            "success": "You nod warmly and leave before they can see your face.",
            "mild_success": "You nod, but your voice goes up at the end. They look thoughtful.",
            "mild_failure": "'Lovely,' you say, and they offer to do the same to the front.",
            "failure": "They ask you to tell the next customer how lovely it is.",
            "critical_failure": "You're so enthusiastic that they book you in for the same again every month, and write it in ink.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_new_salon",
                                "option": "confess_everything",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You nod warmly. After last time you're not risking the salon over the road again.",
                    "failure": "They ask you to say it again, louder, so it can be heard across the road.",
                },
            ],
        },
        {
            "label": "Ask for a change",
            "description": "Be brave. Use words.",
            "critical_success": "They're thrilled to be challenged and fix it beautifully. You become their favourite.",
            "success": "A few careful snips and it's sorted. That wasn't so bad.",
            "mild_success": "They fix it, looking very hurt.",
            "mild_failure": "They fix one bit by ruining another.",
            "failure": "Their lip wobbles. You end up comforting them for an hour and keep the haircut.",
            "critical_failure": "They put down the scissors for good, halfway through, and go away to think about their life.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "difficulty": "hard",
        },
        {
            "label": "Tip and run",
            "description": "Money makes it stop.",
            "critical_success": "The tip is so well received that they give you a voucher and fix the back without being asked.",
            "success": "You're out of the door before the cape hits the floor.",
            "mild_success": "You escape, still wearing a little paper collar.",
            "mild_failure": "You run off still wearing the cape, and have to shuffle back.",
            "failure": "You run into the glass door. They rush out with the little mirror.",
            "critical_failure": "You flee with the cape on and are briefly mistaken for a local superhero with responsibilities.",
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
