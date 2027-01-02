# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_wobbly_manhole [freak_accidents/after_freak_wobbly_manhole.py]: write_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_wobbly_manhole, when "write_back" went well.

EVENT = {
    "id": "then_freak_wobbly_manhole",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_wobbly_manhole",
        "option": "write_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Come Down for Sandwiches",
    "description": "Since you **wrote back to whatever is under the manhole**, things have stayed friendly. Today a damp card pops up through the gap: SANDWICHES. THURSDAY. WE CAN LIFT THE LID.",
    "options": [
        {
            "label": "Peer down and say hello",
            "description": "From a safe distance.",
            "critical_success": "A gloved hand passes up a perfect cucumber sandwich and an old gold coin.",
            "success": "A pleasant chat into the dark, and a very nice egg sandwich.",
            "mild_success": "The sandwich is damp, but kindly meant.",
            "mild_failure": "The echo makes conversation hard.",
            "failure": "You drop your keys down there while waving.",
            "critical_failure": "You lean too far, get one leg wet to the knee and lose a shoe for good.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Lower down a flask",
            "description": "Bring something to the party.",
            "critical_success": "It comes back full of the best soup you have ever tasted, with the recipe.",
            "success": "The flask returns empty and polished, with a thank-you.",
            "mild_success": "It returns half full of something green.",
            "mild_failure": "The string is too short.",
            "failure": "The flask does not come back.",
            "critical_failure": "The flask comes back with a note: WE DO NOT TAKE MILK.",
            "effects": {"social": "+S", "health": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Say you're busy that day",
            "key": "plead_a_prior_engagement",
            "description": "Some doors stay shut.",
            "critical_success": "They reply that they quite understand, and send up a sandwich wrapped to take away.",
            "success": "A single tick comes back. All is well.",
            "mild_success": "A tick, and a small damp frown.",
            "mild_failure": "They ask when you are free, again and again.",
            "failure": "The manhole cover rattles all through Thursday.",
            "critical_failure": "Every drain on the street gurgles your name at lunchtime.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
