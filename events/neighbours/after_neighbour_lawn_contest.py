# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_lawn_contest [neighbours/lawn_contest.py]: recruit_the_snails on a win (in 2 to 8 days)
# May book:
#   then_neighbour_lawn_contest [neighbours/then_neighbour_lawn_contest.py]: pay_them_in_lettuce on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_lawn_contest, when "recruit_the_snails" went well.

EVENT = {
    "id": "after_neighbour_lawn_contest",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_lawn_contest",
        "option": "recruit_the_snails",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Snail Visitors",
    "description": "You were good with the snails and it paid off: they went to work on **Norris's garden**. This evening a few of them are waiting on your doormat. They want to discuss their pay.",
    "options": [
        {
            "label": "Pay them in lettuce",
            "description": "A fair wage for fair munching.",
            "critical_success": "They are so pleased that they polish your path to a shine and guard your lettuces for life.",
            "success": "A fair deal is struck and they glide home happy.",
            "mild_success": "They accept, but want it washed.",
            "mild_failure": "They want a different kind of lettuce, and you only have the ordinary one.",
            "failure": "They take the lettuce and stay to eat your other plants.",
            "critical_failure": "They invite everyone, and the greengrocer's bill is enormous.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Make peace with Norris",
            "description": "Tell him it's gone far enough.",
            "critical_success": "He is so grateful that he shares his secret compost and his best cake.",
            "success": "A handshake over the fence, and the snails stop working.",
            "mild_success": "He agrees to stop fighting until spring.",
            "mild_failure": "He thinks it's a trick and counts his flowers.",
            "failure": "A snail sneezes on his slipper at the worst moment.",
            "critical_failure": "He sees the delegation on your mat and tells the whole street you're their general.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Open a snail racing track",
            "description": "They have talent. Use it.",
            "critical_success": "Race night is a sensation, and the takings are handsome.",
            "success": "A fine evening and a tidy little profit.",
            "mild_success": "The race is still going at bedtime.",
            "mild_failure": "They all go backwards.",
            "failure": "The favourite falls asleep and people want refunds.",
            "critical_failure": "The runners escape into the spectators and you pay for a hat.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
