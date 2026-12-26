# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_reporter_disguise [cast/reporter_disguise.py]: feed_him_nonsense on a win (in 3 to 8 days)
# --- End of story links ---

# Gary went to interview a wheelie bin. It talked.

EVENT = {
    "id": "cast_reporter_wheelie_bin",
    "conditions": {
        "cast": {
            "reporter": "met",
        },
    },
    "once": True,
    "after": {
        "event": "cast_reporter_disguise",
        "option": "feed_him_nonsense",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "title": "The Bin Has Spoken",
    "description": "You sent {reporter} off after a load of nonsense, and he has ended up at the bins. This morning's front page reads 'WHEELIE BIN TELLS ALL', and there's a photograph of your bin with a microphone taped to its lid.",
    "options": [
        {
            "label": "Give a statement on the bin's behalf",
            "description": "No comment, but longer.",
            "critical_success": "You deny everything so gravely that he prints an apology to the bin. The street hasn't stopped talking about it, in a good way.",
            "success": "Your statement is dull enough to end the matter.",
            "mild_success": "He prints your statement as the bin's 'spokesperson'.",
            "mild_failure": "He quotes 'rubbish' as your entire position on the monarchy.",
            "failure": "You accidentally confirm the bin's story.",
            "critical_failure": "He reports that you have silenced the bin. There's a vigil on your drive.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"reporter": "-1"}},
        },
        {
            "label": "Hide inside the bin and answer him",
            "description": "Do the voice.",
            "critical_success": "Your bin voice is magnificent. He wins an award, retires the story at its peak and sends you a hamper.",
            "success": "The bin reveals it knows nothing. He believes it, sadly, and leaves.",
            "mild_success": "The bin gets hiccups halfway through.",
            "mild_failure": "He lifts the lid.",
            "failure": "He lifts the lid with a camera already running.",
            "critical_failure": "It's collection day. You give the rest of your interview from the lorry.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S"},
            "sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Swap bins with next door",
            "description": "Let them have the fame.",
            "critical_success": "Next door love the attention and start giving daily briefings. You're free.",
            "success": "He follows the bin next door. Lovely and quiet.",
            "mild_success": "He follows the bin next door, then comes back for yours.",
            "mild_failure": "Next door notice. They had a much better bin.",
            "failure": "He films you mid-swap: 'SECOND BIN SILENCED'.",
            "critical_failure": "Next door call a residents' meeting about you, with minutes.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Read the article and enjoy it",
            "description": "It's quite well written.",
            "critical_success": "It's the funniest thing you've read all year. You frame it.",
            "success": "A very good laugh with your tea.",
            "mild_success": "Funny, until the bit about your recycling habits.",
            "mild_failure": "Page four is about you, and the bin did not hold back.",
            "failure": "Strangers start asking the bin for advice at all hours.",
            "critical_failure": "The sequel is called 'WHAT THE BIN SAW'.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
