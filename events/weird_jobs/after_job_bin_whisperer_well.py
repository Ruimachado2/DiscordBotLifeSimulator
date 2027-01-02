# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_bin_whisperer [weird_jobs/bin_whisperer.py]: just_empty_them on a win (in 2 to 8 days)
# --- End of story links ---

# Follows job_bin_whisperer, when "just_empty_them" went well.

EVENT = {
    "id": "after_job_bin_whisperer_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_bin_whisperer",
        "option": "just_empty_them",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Postbox Has Heard",
    "description": "News that you sorted out the sulking bins by **simply emptying them** has reached other things on the street. The postbox on Elm Road hasn't had a letter in weeks, and it's refusing to open for the postman.\n\nThe council asks if you'd have a word.",
    "options": [
        {
            "label": "Post it a letter",
            "description": "Practical solutions worked before.",
            "critical_success": "It's so delighted that it pops open and hands you a lost money order that's been stuck inside for years.",
            "success": "It swallows your letter happily and opens up.",
            "mild_success": "It opens a crack.",
            "mild_failure": "It returns your letter, unimpressed by the spelling.",
            "failure": "It eats your stamp and your sleeve.",
            "critical_failure": "It spits out every letter it has into a gale, and you're chasing them all day.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Get the street writing",
            "description": "It needs more than one friend.",
            "critical_success": "Every house on the road sends a postcard. The council gives you a proper payment and a mention in the newsletter.",
            "success": "Plenty of post, and a happy postbox.",
            "mild_success": "A few birthday cards, and it cheers up.",
            "mild_failure": "People say they'd rather send texts, where it can hear them.",
            "failure": "The only thing posted is a chip wrapper.",
            "critical_failure": "The street posts complaints about you.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+L", "success": "+S"},
            "standing": {"critical_success": {"council": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Empty it too",
            "description": "Borrow the postman's sack.",
            "critical_success": "It's exactly what it wanted: a good clear-out. It hums, and the council pays a bonus.",
            "success": "Emptied and relieved. Job done.",
            "mild_success": "It feels a bit used, but it opens.",
            "mild_failure": "There was nothing in it, which was the whole trouble.",
            "failure": "Your arm gets stuck until teatime.",
            "critical_failure": "You're caught with an armful of post and have a great deal of explaining to do.",
            "effects": {"fitness": "+S", "money": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
        },
    ],
}
