# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_reporter_award [cast/reporter_award.py]: pocket_the_chips_and_leave on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_reporter_award, when "pocket_the_chips_and_leave" went well.

EVENT = {
    "id": "after_cast_reporter_award",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_reporter_award",
        "option": "pocket_the_chips_and_leave",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"reporter": "met"}},
    "title": "The Chip Paper",
    "description": "You left Gary's 'award ceremony' early, with your chips and without making a speech. When you unwrap the paper at home, you find **his own private notes** printed backwards in grease all over your supper.",
    "options": [
        {
            "label": "Read it in the mirror",
            "description": "Only fair, after all he's written.",
            "critical_success": "You learn every trap he has planned this month, and it's glorious.",
            "success": "You make out his next disguise. You'll be ready.",
            "mild_success": "You can read one word in three. One of them is 'moustache'.",
            "mild_failure": "It's a list of your own habits, and it's accurate.",
            "failure": "You squint until you get a headache.",
            "critical_failure": "Page two says 'they will read this in a mirror'.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
        },
        {
            "label": "Give it back",
            "description": "A greasy peace offering.",
            "critical_success": "Gary is overcome, swears off royal stories for a whole month and buys you a proper supper.",
            "success": "He thanks you, sounding surprised to have met a nice person.",
            "mild_success": "He takes it and asks what a commoner would want in return.",
            "mild_failure": "He says only royalty is this gracious.",
            "failure": "He interviews you about your handling of documents.",
            "critical_failure": "His headline reads 'HEIR SEIZES PRESS PAPERS'.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Sell it to the library",
            "description": "Local history, smelling of vinegar.",
            "critical_success": "Mrs Quill pays you very well for it, out of a tin marked 'Gary', and files it where he'll never get it back.",
            "success": "A modest fee, and a whisper of thanks.",
            "mild_success": "A very small fee, for a very small paper.",
            "mild_failure": "Grease on library premises earns you a look.",
            "failure": "It's refused, and follows you home smelling of cod.",
            "critical_failure": "He borrows it that afternoon and writes about your greed.",
            "critical_success_effects": {"money": 300},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20},
        },
    ],
}
