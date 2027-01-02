# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_cold_spot_sofa [supernatural/cold_spot_sofa.py]: offer_it_a_cushion on a win (in 2 to 8 days)
# May book:
#   then_super_cold_spot_sofa [supernatural/then_super_cold_spot_sofa.py]: knit_it_a_blanket on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_cold_spot_sofa, when "offer_it_a_cushion" went well.

EVENT = {
    "id": "after_super_cold_spot_sofa",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_cold_spot_sofa",
        "option": "offer_it_a_cushion",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Cold Spot Has a Request",
    "description": "**You gave the cold spot on your sofa a cushion**, and it seems to have taken that as the start of something. This evening the remote is frosted over and pointing politely at the telly.",
    "options": [
        {
            "label": "Watch its programme with it",
            "description": "It clearly likes gardening.",
            "critical_success": "You share a splendid evening, and it warms your feet as a thank-you.",
            "success": "A friendly hour of hedges. You both doze off.",
            "mild_success": "You sit through three hedges and lose one toe to the chill.",
            "mild_failure": "It keeps changing channel just as things get good.",
            "failure": "It wants to watch all the week's episodes at once. In the cold.",
            "critical_failure": "The telly freezes on a close-up of a marrow and stays there until morning.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
        {
            "label": "Knit it a blanket",
            "description": "A proper present.",
            "critical_success": "The blanket turns out lovely, and the cold spot wears it so you can finally see where to sit.",
            "success": "It settles under the blanket with something very like a purr.",
            "mild_success": "It likes the blanket, apart from the colour, which it flings at the lamp.",
            "mild_failure": "You drop so many stitches that it's more of a net. It tries to be nice.",
            "failure": "The wool freezes to your needles and you spend the night thawing them.",
            "critical_failure": "It takes the blanket as an insult and chills the whole room.",
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Set some house rules",
            "description": "It's your sofa.",
            "critical_success": "It agrees to everything and even moves up to make room for guests.",
            "success": "A firm chat, a polite cold breeze and a deal: its side, your side.",
            "mild_success": "It keeps to its side on weekdays.",
            "mild_failure": "It listens, then stretches out across both cushions.",
            "failure": "It goes quiet and cold for the rest of the evening, to make sure you notice.",
            "critical_failure": "It draws up rules of its own in frost on the window, and yours are not on the list.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
