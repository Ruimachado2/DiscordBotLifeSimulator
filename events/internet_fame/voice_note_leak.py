# The Wrong Voice Note

EVENT = {
    "id": "net_voice_note_leak",
    "conditions": {"flags": ["has_job"]},
    "stages": ["young_adult", "adult"],
    "title": "The Wrong Voice Note",
    "description": (
        "You sent a four-minute voice note, in which you rant about the "
        "weather, your boss's shirts and the idea of beige, to a group chat "
        "of two hundred people. It was meant for one friend.\n\n"
        "Somebody has set it to music. It is now number three in a "
        "playlist you didn't know existed."
    ),
    "options": [
        {
            "label": "Own it",
            "description": "Yes, that was me. Yes, the shirts are awful.",
            "critical_success": "Owning it makes you a hero of the beige-hating community. A national paint brand sends you a bright pink sample.",
            "success": "People love how unashamed you are. The voice note becomes a catchphrase and, mercifully, a good one.",
            "mild_success": "Some people find it funny and some find it rude. You feel roughly equal on both counts.",
            "mild_failure": "You say 'that was me' and several people reply 'we know' with a sad face.",
            "failure": "Your boss's shirts are mentioned by name. Your boss has a very good memory.",
            "critical_failure": "Your boss, it turns out, is in the group chat. The shirt, it turns out, was a present from his late wife.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "People love how unashamed you are. Having no boss to mention it to, you enjoy every minute.",
                    "failure": "Your old boss hears about the shirts anyway, and sends a message that is just a shirt.",
                    "mild_success": "It becomes a catchphrase. Somebody at the job centre quotes it at you.",
                    "critical_failure": "A shirt company sues over 'beige'. You have no boss to hide behind.",
                },
            ],
        },
        {
            "label": "Delete it everywhere",
            "description": "Stealth. Speed. Shame.",
            "critical_success": "You vanish every copy in minutes. It is as if the beige never happened, and you feel oddly sad about it.",
            "success": "You delete the original and ask kindly for the rest. Most people oblige.",
            "mild_success": "You delete most of it. A few copies live on, in dark corners of the internet.",
            "mild_failure": "You delete the wrong note instead, a lovely one to your gran.",
            "failure": "Deleting it makes people want to hear it. It's re-posted six times by lunch.",
            "critical_failure": "The deletion triggers a 'this message was deleted' notice that is read aloud, with feeling, by a man called Kev.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Record a follow-up",
            "description": "A four-minute apology, this time in sunnier tones.",
            "critical_success": "The apology is so warm that people want more. Your follow-up trends, and you are asked to do a bedtime story for charity.",
            "success": "It's charming and brief. People say they love it, and some even mean it.",
            "mild_success": "The apology is fine. It's longer than the rant, which people mention.",
            "mild_failure": "You ramble in the follow-up as well. Now there are two voice notes about beige.",
            "failure": "The follow-up accidentally goes to a different, much more important, group chat.",
            "critical_failure": "In the apology you mention a few extra things you hate. They are then added to the playlist.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Turn off your phone for a day",
            "description": "Let the storm pass. Make toast.",
            "critical_success": "A peaceful day of toast and cardigans. By the time you turn it on, the internet has found a goat on a roof.",
            "success": "You make beans on toast and read a book. The world has moved on by morning.",
            "mild_success": "Mostly peaceful, except for the very loud silence where the notifications used to be.",
            "mild_failure": "You turn it back on a bit early and see everything, all at once.",
            "failure": "People knock on your door instead. Four of them. One has a camera.",
            "critical_failure": "You switch it off and a neighbour, who heard the note on the bus, plays it to you through the wall.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-XS"},
        },
    ],
}
