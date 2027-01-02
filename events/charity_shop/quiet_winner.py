# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_bingo_regulars [charity_shop/bingo_regulars.py]: fix_it_for_the_quiet_one on a win (in 3 to 9 days)
# --- End of story links ---

# Follows helping the quiet one at the bingo.

EVENT = {
    "id": "thrift_quiet_winner",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "She's on a Roll",
    "description": "The quiet woman from the day centre has found out that she likes winning. She's on your step with a book of raffle tickets, a lucky troll doll and big plans.",
    "after": {
        "event": "thrift_bingo_regulars",
        "option": "fix_it_for_the_quiet_one",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Share a ticket's cost",
            "key": "go_halves_on_a_ticket",
            "description": "She's feeling lucky.",
            "critical_success": "Your ticket wins the big hamper and an envelope. She insists the troll did it.",
            "success": "You win a modest prize and she splits it to the penny.",
            "mild_success": "You win a bottle of bubble bath. She takes the bubbles.",
            "mild_failure": "You win nothing, and she says you held the ticket wrong.",
            "failure": "The troll is blamed, then you are.",
            "critical_failure": "You've paid for the whole book and won a single coat hanger.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Get her talking to the others",
            "description": "Winning is better with company.",
            "critical_success": "By teatime she's running the raffle herself, loudly, and everyone adores her.",
            "success": "She sits with the regulars and doesn't stop chatting.",
            "mild_success": "She says hello to two of them.",
            "mild_failure": "She says the others are only after her winnings.",
            "failure": "A row breaks out over whose chair is lucky.",
            "critical_failure": "She beats them all at dominoes and nobody will speak to either of you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Wish her luck from the door",
            "description": "Some lucky runs are best left alone.",
            "critical_success": "She leaves you the troll for safe keeping, and you sleep wonderfully.",
            "success": "She trots off happily.",
            "mild_success": "She trots off, looking back once.",
            "mild_failure": "She waits to see if you'll change your mind.",
            "failure": "She says you've jinxed it.",
            "critical_failure": "She comes back every hour to report how unlucky you've made her.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
