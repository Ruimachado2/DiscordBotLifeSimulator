# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_ex_neighbour_party [cast/ex_neighbour_party.py]: put_a_pillow_over_your_head on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows cast_ex_neighbour_party, when "put_a_pillow_over_your_head" went badly.

EVENT = {
    "id": "after_cast_ex_neighbour_party",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_ex_neighbour_party",
        "option": "put_a_pillow_over_your_head",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"ex": "met"}, "flags": ["ex_neighbour"]},
    "title": "The Song Stuck in Your Head",
    "description": "Even with a pillow over your head, you heard the song from the party your ex threw. Days later it is **still going round your head**, and you've just sung the chorus at the woman in the bakery.",
    "options": [
        {
            "label": "Replace it",
            "description": "Learn a worse song on purpose.",
            "critical_success": "You pick an advert song so catchy that the old song is gone for good, and you win a singing contest with it.",
            "success": "A sailors' song does the job. Peace at last.",
            "mild_success": "Now you've got both, taking turns.",
            "mild_failure": "They blend into one terrible song.",
            "failure": "The new one turns out to be another version of the old one.",
            "critical_failure": "You're heard singing it under your ex's window, by accident.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Sing it to the end",
            "description": "Loudly, properly, once.",
            "critical_success": "You sing it so well that a stranger applauds, and you find it's only a song now.",
            "success": "You get to the last note and it lets go. You feel light.",
            "mild_success": "It goes, though the dance stays in your knees.",
            "mild_failure": "You can't remember the ending, so round it goes.",
            "failure": "You cry in the bread aisle.",
            "critical_failure": "Somebody films it, and it's sent to your ex.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Go dancing",
            "description": "Make new memories with your feet.",
            "critical_success": "You dance till closing with a new crowd and can't remember what was bothering you.",
            "success": "A good sweaty night and a whole new set of tunes.",
            "mild_success": "A few dances. Your shoes pinch.",
            "mild_failure": "They play it. Of course they play it.",
            "failure": "You do the old dance without thinking and knock over a table.",
            "critical_failure": "Your ex is there, and the whole room clears to watch.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"fitness": 1},
        },
    ],
}
