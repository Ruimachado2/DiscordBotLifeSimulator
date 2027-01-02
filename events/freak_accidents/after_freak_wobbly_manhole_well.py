# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_wobbly_manhole [freak_accidents/wobbly_manhole.py]: keep_spinning_and_make_it_a_dance on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_wobbly_manhole, when "keep_spinning_and_make_it_a_dance" went well.

EVENT = {
    "id": "after_freak_wobbly_manhole_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_wobbly_manhole",
        "option": "keep_spinning_and_make_it_a_dance",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Another Spinner",
    "description": "Your dance on the wobbly manhole cover went down nicely, and now you have competition. A man in sequins has found a cover of his own across the high street and is **spinning at you, pointedly**.",
    "options": [
        {
            "label": "Challenge him to a dance-off",
            "description": "There can be only one.",
            "critical_success": "You spin like a top, he bows and hands you his sequins, and the hat overflows.",
            "success": "You edge it on applause and take the hat.",
            "mild_success": "An honourable draw.",
            "mild_failure": "He has a routine and you have a wobble.",
            "failure": "You're dizzy and walk into a planter.",
            "critical_failure": "Your cover flips you into the arms of a traffic warden, who fines you both.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Form a double act",
            "description": "Two covers, one show.",
            "critical_success": "'The Spinning Pair' is the hit of the season and you're booked for every summer fete.",
            "success": "A smart routine and a split hat.",
            "mild_success": "You nearly keep time.",
            "mild_failure": "He insists on top billing.",
            "failure": "You spin into each other.",
            "critical_failure": "The road gives an almighty groan, he blames you and takes the hat.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
        },
        {
            "label": "Let him have it",
            "description": "Stop dancing on manholes, politely.",
            "critical_success": "You applaud so warmly that he teaches you to tap dance for nothing.",
            "success": "It's nice to watch for once.",
            "mild_success": "You watch, with only a small pang.",
            "mild_failure": "The crowd asks where the good one went, then decides he's it.",
            "failure": "He tells everyone you were scared.",
            "critical_failure": "His cover sticks, yours spins on its own and you're left chasing it up the road.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
