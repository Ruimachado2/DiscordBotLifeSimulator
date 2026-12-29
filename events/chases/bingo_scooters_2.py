# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_bingo_scooters_1 [chases/bingo_scooters_1.py]: any option except hand_back_the_money on a loss (next day)
# --- End of story links ---

# The bingo chase, last chance (after chase_bingo_scooters_1).

EVENT = {
    "id": "chase_bingo_scooters_2",
    "title": "Doris Has You Surrounded",
    "description": (
        "CHASE. Day two. They've charged their batteries overnight and called in "
        "reinforcements from the Tuesday whist club. You're in a car park and they've "
        "formed a circle around you. Very slowly, the circle is getting smaller.\n\n"
        "Doris raises her whistle. This ends now."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Leap over the scooters",
            "description": "They're low. You're desperate.",
            "critical_success": "You vault over Doris's scooter like a gymnast and away. Behind you, a slow, grudging round of applause. You got away with it.",
            "success": "You hurdle two scooters and a shopping trolley and you're through. They can't turn fast enough. Free!",
            "mild_success": "You clip a basket on the way over but land running. You're away, and you got away with it.",
            "mild_failure": "You catch your foot on a handlebar and land in a heap. They charge you for the jar, and take your pride.",
            "failure": "You land on a scooter and get driven back to the bingo hall. They charge you for the jar and make you call the numbers all night.",
            "critical_failure": "You land badly, very badly, in front of forty pensioners.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"health": "-L", "money": "-M"},
            "sets": {"flags": ["escaped_a_chase"]},
            "deadly": "Jumped over a mobility scooter and didn't land it",
        },
        {
            "label": "Challenge Doris to a game of bingo",
            "description": "Win and they go home. Lose and you pay for the jar.",
            "critical_success": "You win with a full house on the last number. Doris shakes your hand. You're even, fair and square.",
            "success": "You win! The pensioners honour the bet, muttering. It's over, and nobody mentions the jar again.",
            "mild_success": "You win on a technicality. Doris says she'll appeal. It's over.",
            "mild_failure": "Doris wins. She's been playing for sixty years. You pay for the jar.",
            "failure": "Doris wins, and you do the washing up for the whole club, and you pay for the jar.",
            "critical_failure": "Doris wins before you've even got a pen. You pay for the jar and wash up for a month.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "sets": {"flags": ["escaped_a_chase"]},
        },
        {
            "label": "Surrender with dignity",
            "description": "Hands up. Ask for a cup of tea.",
            "critical_success": "They're so impressed by your manners that they let you off with a small donation. And they give you a cup of tea.",
            "success": "They take what the jar was worth, by their reckoning, and give you a cup of tea and a lecture. It's over.",
            "mild_success": "They take a contribution and give you a very weak cup of tea. It's over.",
            "mild_failure": "They take your change, and there's no tea. It's over.",
            "failure": "They take your change and your shoelaces. It's over.",
            "critical_failure": "They take your change and put your photo on the bingo hall wall. Forever.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "money": "-S"},
            "money_lost": {"mild_success": "-S", "success": "-S", "critical_success": "-XS"},
        },
    ],
}
