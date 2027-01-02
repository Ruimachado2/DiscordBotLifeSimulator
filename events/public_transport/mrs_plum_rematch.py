# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_coach_mystery_tour [public_transport/coach_mystery_tour.py]: run_the_back_seat_card_school (in 7 to 18 days)
# --- End of story links ---

# Mrs Plum Wants a Rematch

EVENT = {
    "id": "bus_mrs_plum_rematch",
    "stages": ["adult", "senior"],
    "after": {
        "event": "bus_coach_mystery_tour",
        "option": "run_the_back_seat_card_school",
        "in_days": [7, 18],
    },
    "once": True,
    "title": "Mrs Plum Wants a Rematch",
    "description": "There's a plastic rain hat at the door, and under it Mrs Plum from seat nine of the mystery coach. She has a fresh pack of cards, a bag of matchsticks and the look of someone who has thought of nothing else.",
    "options": [
        {
            "label": "Deal her in",
            "description": "Kitchen table, best of five.",
            "critical_success": "You win so handsomely that she bows, pays up and leaves you the hat.",
            "success": "A tidy win. She pays up in coins warm from her cardigan.",
            "mild_success": "It's a draw. She says she'll be back.",
            "mild_failure": "She wins the matchsticks and the last of the milk.",
            "failure": "She wins all your money, even the loose coins you had lying around.",
            "critical_failure": "She wins, then plays your kettle for double or nothing and wins that too.",
            "effects": {"happiness": "+M", "money": "+S"},
            "difficulty": "hard",
            "money_lost": {"failure": "-S", "critical_failure": -90},
        },
        {
            "label": "Ask her to teach you the shuffle",
            "description": "Respect where it's due.",
            "critical_success": "She teaches you the lot, including the one she swore never to pass on.",
            "success": "You learn to shuffle cards like a professional gambler.",
            "mild_success": "You learn half of it and spray the rest round the room.",
            "mild_failure": "She gives up on your thumbs.",
            "failure": "You learn nothing and she eats your biscuits.",
            "critical_failure": "You shuffle the cards into a neighbour's fish tank. Don't ask.",
            "effects": {"intelligence": "+M", "social": "+S"},
        },
        {
            "label": "Put the kettle on and hide the cards",
            "description": "Tea, no stakes.",
            "critical_success": "Over tea she admits she only wanted company, and brings a cake every time after.",
            "success": "A lovely afternoon of gossip about everyone on the coach.",
            "mild_success": "She talks about the egg smell for an hour.",
            "mild_failure": "She finds the cards. You lose a button.",
            "failure": "She leaves offended and tells seats one to eight.",
            "critical_failure": "She stays until midnight playing patience, loudly.",
            "effects": {"stress": "-M", "social": "+S"},
            "difficulty": "easy",
        },
    ],
}
