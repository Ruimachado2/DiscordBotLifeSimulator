# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_pickling_phase [food_disasters/pickling_phase.py]: sell_them_at_a_market_stall on a win (in 2 to 8 days)
# May book:
#   then_food_pickling_phase [food_disasters/then_food_pickling_phase.py]: teach_him_to_pickle on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_pickling_phase, when "sell_them_at_a_market_stall" went well.

EVENT = {
    "id": "after_food_pickling_phase",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_pickling_phase",
        "option": "sell_them_at_a_market_stall",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Best Customer",
    "description": "Since your **pickle stall**, one customer has been thinking about nothing else. A small man with an empty jar is waiting. 'More,' he says. 'And I want to know your secret.'",
    "options": [
        {
            "label": "Make him a fresh batch",
            "description": "Back to the jars.",
            "critical_success": "He declares it your masterpiece and orders for the whole Pickle Society.",
            "success": "He pays happily and hugs the jar.",
            "mild_success": "He buys it, but says the first was tangier.",
            "mild_failure": "The new batch will not fizz. He waits, sadly.",
            "failure": "You use the wrong vinegar and he can tell from across the road.",
            "critical_failure": "The whole batch explodes like fireworks and you pay to clean his coat.",
            "effects": {"money": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach him to pickle",
            "description": "Share the craft.",
            "critical_success": "He turns out to be a natural and names his first jar after you.",
            "success": "A happy afternoon of chopping together.",
            "mild_success": "He mostly eats the ingredients.",
            "mild_failure": "He argues with every step.",
            "failure": "He cuts the onions so badly that you both cry for an hour.",
            "critical_failure": "He sets up a stall next to yours with your recipe and a bigger sign.",
            "effects": {"social": "+M", "intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Guard the secret",
            "description": "Say nothing, mysteriously.",
            "critical_success": "The mystery makes your pickles a local legend. He pays just to smell a jar.",
            "success": "He respects the mystery and buys your last jar.",
            "mild_success": "He narrows his eyes and leaves, to return.",
            "mild_failure": "He guesses 'vinegar'. You have to admit he is close.",
            "failure": "He follows you round the shops, sniffing.",
            "critical_failure": "He tells the market inspector you are hiding something, and the inspector takes a jar away.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
