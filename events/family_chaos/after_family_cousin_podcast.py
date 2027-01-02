# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_cousin_podcast [family_chaos/cousin_podcast.py]: take_over_the_podcast on a loss (in 2 to 8 days)
# May book:
#   then_family_cousin_podcast [family_chaos/then_family_cousin_podcast.py]: start_a_rival_podcast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows family_cousin_podcast, when "take_over_the_podcast" went badly.

EVENT = {
    "id": "after_family_cousin_podcast",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_cousin_podcast",
        "option": "take_over_the_podcast",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Podcast Peace Talks",
    "description": "Your attempt to **take over your cousin's podcast** ended in an argument. Now your cousin has sent an invitation, written on a flap of cardboard, to 'Episode Two: The Reckoning'.",
    "options": [
        {
            "label": "Say sorry on air",
            "description": "Say you were wrong.",
            "critical_success": "Your apology is so sweet that you both cry a little into the microphone. It is the best episode yet.",
            "success": "Your cousin accepts, plays a little jingle and all is well.",
            "mild_success": "Your cousin accepts, but edits in a sad trombone.",
            "mild_failure": "Your cousin asks you to say it again, with more feeling, nine times.",
            "failure": "You add the word 'but'. It goes downhill from there.",
            "critical_failure": "You apologise for the wrong thing and reveal there were two things.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Challenge them to a quiz",
            "description": "Settle it properly.",
            "critical_success": "You lose on purpose by one point, gracefully, and your cousin glows for a week.",
            "success": "A lively quiz, a fair draw and a truce.",
            "mild_success": "The quiz runs out of questions before the grudge runs out.",
            "mild_failure": "You disagree about the capital of somewhere for half an hour.",
            "failure": "Your cousin wrote the questions. All of them are about your cousin.",
            "critical_failure": "The quiz ends with the cardboard box in two pieces and you replacing the microphone.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Start a rival podcast",
            "description": "If they can do it, so can you.",
            "critical_success": "Your show is a hit and your cousin asks to be a guest, very politely.",
            "success": "You find your voice and a handful of loyal listeners.",
            "mild_success": "Your one listener is your cousin, taking notes.",
            "mild_failure": "Your first episode is forty minutes of you finding the record button.",
            "failure": "Your cousin does an episode all about yours.",
            "critical_failure": "The whole family is made to choose, and they choose the other one.",
            "effects": {"happiness": "+S", "social": "+S", "stress": "+S"},
            "failure_effects": {"stress": 20},
        },
    ],
}
