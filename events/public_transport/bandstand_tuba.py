# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_tuba_owner [public_transport/tuba_owner.py]: ask_for_a_lesson_first on a big win (in 5 to 12 days)
# --- End of story links ---

# A Tuba at the Bandstand

EVENT = {
    "id": "bus_bandstand_tuba",
    "after": {
        "event": "bus_tuba_owner",
        "option": "ask_for_a_lesson_first",
        "outcome": "big_win",
        "in_days": [5, 12],
    },
    "once": True,
    "title": "A Tuba at the Bandstand",
    "description": "The small round man with enormous lungs is back. His band plays in the park on Sunday, his second tuba player has a cold, and he says you're the only other person he's heard get through most of a tune in a hallway.",
    "options": [
        {
            "label": "Play the solo",
            "description": "All of it, this time.",
            "critical_success": "Ducks weep. The hat comes back heavy with notes.",
            "success": "A fine, fat solo. You get your share of the hat.",
            "mild_success": "You play most of it, with confidence.",
            "mild_failure": "You come in a bar early and stay a bar early.",
            "failure": "Nothing but air. A toddler does the tune for you.",
            "critical_failure": "The note sets off every alarm on the high street, and there's a window to pay for.",
            "effects": {"happiness": "+L", "money": "+S"},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stand at the back and go oom",
            "description": "One note, well placed.",
            "critical_success": "Your oom is so perfectly timed that the band asks you back for good.",
            "success": "A solid afternoon of oom-pah. You feel part of something.",
            "mild_success": "Mostly oom, some pah by mistake.",
            "mild_failure": "You lose count and oom into the silence.",
            "failure": "You doze against the tuba.",
            "critical_failure": "You take a huge breath, lean back and topple off the bandstand, and the tuba lands on top of you. It plays one last, muffled oom.",
            "effects": {"social": "+M", "happiness": "+S"},
            "difficulty": "easy",
            "deadly": "Went oom off the back of the bandstand",
        },
        {
            "label": "Turn the pages instead",
            "description": "A vital job, probably.",
            "critical_success": "You turn them so elegantly that the conductor offers you a biscuit from his own tin.",
            "success": "Every page on time. Nobody notices, which is the point.",
            "mild_success": "You turn two at once, only once.",
            "mild_failure": "The wind takes the middle page of the music.",
            "failure": "You drop the lot in the duck pond.",
            "critical_failure": "The band plays another tune entirely, at you.",
            "effects": {"intelligence": "+S", "social": "+S"},
        },
    ],
}
