# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_wedding_rings [friends/wedding_rings.py]: confess_to_friend on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_wedding_rings, when "confess_to_friend" went badly.

EVENT = {
    "id": "after_friend_wedding_rings",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_wedding_rings",
        "option": "confess_to_friend",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["best_friend"]},
    "title": "The Peacock Delivers",
    "description": "Your **confession about the rings** did not go well at the wedding. Today a small parcel arrives from the big country house. At last, the peacock has given back both rings, the natural way. They have been washed.",
    "options": [
        {
            "label": "Deliver them in person",
            "description": "With flowers. Lots of flowers.",
            "critical_success": "Your best friend bursts into happy tears, and the couple take you out for the meal you all deserve.",
            "success": "A hug on the doorstep. You're forgiven.",
            "mild_success": "They take the rings and let you in for one cup.",
            "mild_failure": "They take the rings and shut the door, gently.",
            "failure": "You drop one down the drain by the step.",
            "critical_failure": "The peacock has followed you, and eats them again.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-S", "stress": 15},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Post them with an apology",
            "description": "Signed for at the door.",
            "critical_success": "Your letter is so lovely that it's read out at their first dinner party, fondly.",
            "success": "A short, warm message comes back.",
            "mild_success": "A thumbs up arrives. It's a start.",
            "mild_failure": "No reply.",
            "failure": "The parcel goes to the wrong address.",
            "critical_failure": "You forget the stamp, and they have to pay to collect your apology.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Have them polished first",
            "description": "Make them better than new.",
            "critical_success": "The jeweller finds them so lovely that he writes their names on them for free, and your friend is amazed.",
            "success": "They gleam. It's a good peace offering.",
            "mild_success": "A nice shine, though it costs you a lunch.",
            "mild_failure": "The jeweller notices a smell of peacock.",
            "failure": "The engraving has the wrong date.",
            "critical_failure": "The jeweller swaps them in error, and you pay to get them back.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
    ],
}
