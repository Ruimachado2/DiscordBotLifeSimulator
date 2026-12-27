# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_reporter_wheelie_bin [cast/reporter_wheelie_bin.py]: feed_him_nonsense on a win (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# Gary tries a disguise (see diary_reporters.py for how he arrived).

EVENT = {
    "id": "cast_reporter_disguise",
    "title": "The New Window Cleaner",
    "description": (
        "A new window cleaner is up a ladder outside. He has a very large moustache, "
        "a notebook in his bucket and no water.\n\n"
        "'Lovely windows,' says {reporter} the reporter. 'Much like the ones at the "
        "palace you definitely grew up in, eh?'"
    ),
    "conditions": {"cast": {"reporter": "met"}},
    "weight": 3,
    "options": [
        {
            "label": "Play dumb",
            "description": "What palace? What windows?",
            "critical_success": "You are so convincingly blank that {reporter} doubts his whole career and goes home for a lie down.",
            "success": "You stare at him until he gives up and climbs down.",
            "mild_success": "He leaves, but writes 'suspiciously vague' on his hand.",
            "mild_failure": "You say 'Which palace?' He circles the word 'which' three times.",
            "failure": "'The small one,' you say, joking. He nearly falls off the ladder with joy.",
            "critical_failure": "You do a sarcastic royal wave. He has a camera in the sponge.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"reporter": "-1"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Feed him nonsense",
            "conduct": "shifty",
            "description": "Tell him the truth is in the bins.",
            "critical_success": "{reporter} spends a week in the recycling and emerges with a local paper award for a feature on yoghurt pots. He is delighted.",
            "success": "He thanks you in a whisper and goes to interview a wheelie bin.",
            "mild_success": "He believes about half of it, which keeps him busy until tea.",
            "mild_failure": "He checks the bins. He finds your old school report.",
            "failure": "Your nonsense goes on his blog as 'a source close to the throne'.",
            "critical_failure": "He prints that the royal family lives in your bins. The neighbours come to look.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Take the ladder away",
            "description": "Gently. Mostly.",
            "critical_success": "He stays up there long enough to rethink everything, then promises to take a week off.",
            "success": "You move the ladder. He has a long, quiet think on the windowsill.",
            "mild_success": "He climbs down the drainpipe, offended but unhurt.",
            "mild_failure": "The ladder is heavier than it looks and so is your back now.",
            "failure": "He films you doing it and calls it 'palace security'.",
            "critical_failure": "The ladder goes through a neighbour's greenhouse.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "money": "-S"},
            "sets": {"cast": {"reporter": "-1"}},
            "critical_failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
