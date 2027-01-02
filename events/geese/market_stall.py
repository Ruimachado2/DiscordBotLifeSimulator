# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_market_stall [geese/after_geese_market_stall.py]: haggle_for_the_lucky_dip on a win (in 2 to 8 days)
#   after_geese_market_stall_badly [geese/after_geese_market_stall_badly.py]: haggle_for_the_lucky_dip on a loss (in 2 to 8 days)
# --- End of story links ---

# Shops: the geese have a market stall.

EVENT = {
    "id": "geese_market_stall",
    "title": "The Goose Stall",
    "description": "The geese have a stall at the market. Today they're selling one left wellington boot, a jar of very good pondweed chutney and a box marked 'THINGS WE FOUND (YOURS, POSSIBLY)'.\n\nThe stallholder does not give receipts.",
    "options": [
        {
            "label": "Buy a jar of the chutney",
            "description": "Support local business.",
            "critical_success": "It's the best chutney there has ever been. The stallholder slips a second jar in your bag, which is unheard of.",
            "success": "Delicious. The stallholder is visibly proud.",
            "mild_success": "It's a strange taste, and you're slowly starting to like it.",
            "mild_failure": "It's mostly pond.",
            "failure": "You drop the jar right in front of them.",
            "critical_failure": "You pull a face while tasting it, and the whole market sees the stallholder see you.",
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"money": "-S", "happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Bargain for the lucky dip",
            "key": "haggle_for_the_lucky_dip",
            "description": "Never pay the first price they honk.",
            "critical_success": "You bargain so beautifully that all the geese gather to watch. Inside the box is a forgotten purse of yours, or one very like it.",
            "success": "You agree a fair price and dig out some coins someone lost long ago.",
            "mild_success": "You find a few old pennies and feel you didn't lose any money.",
            "mild_failure": "You win a single glove.",
            "failure": "You end up paying more than the first price.",
            "critical_failure": "You offend the stallholder so badly that you pay up just to be allowed to leave.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Say that welly is yours",
            "description": "It might be. You had one like it.",
            "critical_success": "It is yours! You'd forgotten all about it, and they hand it over very seriously, like it's a big occasion.",
            "success": "They take your word for it.",
            "mild_success": "They let you have it after a long, long stare.",
            "mild_failure": "They ask you to try it on. It doesn't fit.",
            "failure": "The real owner is standing right there.",
            "critical_failure": "They produce paperwork proving it was never yours. Lying to a market goose has consequences.",
            "conduct": "shifty",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Just browse",
            "description": "Looking is free.",
            "critical_success": "You spot a fault in their scales, mention it kindly and are thanked warmly.",
            "success": "A pleasant look round all the bits and pieces.",
            "mild_success": "You browse until the stallholder starts breathing heavily at you.",
            "mild_failure": "You pick something up and aren't allowed to put it down.",
            "failure": "You're charged a looking fee in the form of your lunch.",
            "critical_failure": "You lean on the table. The table wasn't strong enough.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
