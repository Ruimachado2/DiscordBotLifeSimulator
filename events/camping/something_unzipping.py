# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_about_those_teabags [camping/teabags.py]: ask_who_s_there on high failure (in 4 to 12 days)
# --- End of story links ---

# Something Unzipping

EVENT = {
    "id": "camp_something_unzipping",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Something Unzipping",
    "description": "It's three in the morning. Something outside is slowly unzipping your porch, pausing, and zipping it up again.",
    "options": [
        {
            "label": "Burst out with a torch",
            "description": "In your socks. No plan.",
            "critical_success": "It's a badger with a lost wallet in its mouth. It drops it at your feet and leaves with a nod.",
            "success": "You shout 'Oi!' and whatever it was flees, leaving behind your own sausages.",
            "mild_success": "You find only a swinging zip. Still, you were very brave at it.",
            "mild_failure": "You trip over a guy rope and go face first into the washing-up bowl.",
            "failure": "It was the warden checking zips. Neither of you will ever speak of this.",
            "critical_failure": "It is a badger, it was busy, and it has strong views about torches.",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "deadly": "Went out in their socks to investigate a zip and lost an argument with a badger.",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["was_werewolf"],
                        "form": ["human"],
                    },
                    "success": "You still have a bit of the growl. Whatever it was flees, leaving your own sausages.",
                },
            ],
        },
        {
            "label": "Ask who's there",
            "description": "Politely, from inside.",
            "critical_success": "A small voice apologises, says it had the wrong tent and posts a voucher through the flap.",
            "success": "Whoever it is says 'nobody', very convincingly, and goes away.",
            "mild_success": "Silence. Then a polite cough. Then nothing until morning.",
            "mild_failure": "It asks who's there back. This goes on until sunrise.",
            "failure": "It says your name, asks if you've got any teabags, and waits.",
            "critical_failure": "It says it'll wait. It's still there when you wake, breathing patiently.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-XS",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
        {
            "label": "Pull the sleeping bag over your head",
            "description": "If you can't see it, it's a bird.",
            "critical_success": "You're asleep at once and dream of a lovely quiet hotel. You wake up glowing.",
            "success": "You nod off. In the morning your porch has been zipped up very neatly.",
            "mild_success": "You sleep, in short bursts, with one eye open.",
            "mild_failure": "It's too hot in there, and the zip noises seem to be getting closer.",
            "failure": "You lie rigid until dawn, convinced every leaf is a burglar.",
            "critical_failure": "You zip your own bag so tight that the warden has to cut you out.",
            "difficulty": "easy",
            "effects": {
                "health": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
    ],
}
