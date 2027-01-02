# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   adolescence_borrowed_hoodie [adolescence/borrowed_hoodie.py]: keep_wearing_it_and_say_nothing (in 40 to 100 days)
# --- End of story links ---

# The Hoodie, Again
# The person whose hoodie you never gave back.

EVENT = {
    "id": "adolescence_hoodie_owner",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "adolescence_borrowed_hoodie",
        "option": "keep_wearing_it_and_say_nothing",
        "outcome": "any",
        "in_days": [40, 100],
    },
    "title": "That Is My Hoodie",
    "description": "It's a cold evening at the bus stop, and you're wearing the old hoodie without thinking about it.\n\nThe person beside you has gone very still. 'I know that cuff,' they say. 'I chewed that cuff.'",
    "options": [
        {
            "label": "Give it back at last",
            "conduct": "honest",
            "description": "Right now, take it off and hand it over.",
            "critical_success": "They are so touched that you looked after it so well for so long that they share their chips with you the whole way home.",
            "success": "They put it on, smile and say it smells full of old memories.",
            "mild_success": "They take it, sniff it and hold it at arm's length, but say thanks.",
            "mild_failure": "It no longer fits them. Now nobody wants it and you're cold.",
            "failure": "They ask what happened to the drawstring. You do not know.",
            "critical_failure": "They say they spent an entire winter cold and want it noted.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
        {
            "label": "Ask them out",
            "description": "Either you're meant to be together or you're a thief.",
            "critical_success": "'I lent it to you on purpose,' they say. 'You took ages.' Neither of you gets on the bus.",
            "success": "They say yes, on the condition that they get hoodie weekends.",
            "mild_success": "A coffee first. They spend most of it looking at the cuff, then ask about next week.",
            "mild_failure": "They'd like the hoodie first and will think about the rest.",
            "failure": "They laugh so much they miss their bus, which they also blame on you.",
            "critical_failure": "Their partner arrives, wearing a matching one.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "sets": {"partner": "dating"},
            "conditions": {"partner": "single"},
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "'Lots of hoodies have that stain.'",
            "critical_success": "You are so convincing that they apologise and buy you a tea.",
            "success": "They let it go, but they don't look like they believe you.",
            "mild_success": "They let it go but follow you onto the bus to look.",
            "mild_failure": "They show you the name tag. You'd never checked.",
            "failure": "The whole bus queue takes their side.",
            "critical_failure": "Their mum is on the bus. She sewed the name in.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
        },
    ],
}
