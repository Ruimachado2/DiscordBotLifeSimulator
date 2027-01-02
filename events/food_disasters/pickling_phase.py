# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_pickling_phase [food_disasters/after_food_pickling_phase.py]: sell_them_at_a_market_stall on a win (in 2 to 8 days)
#   after_food_pickling_phase_badly [food_disasters/after_food_pickling_phase_badly.py]: sell_them_at_a_market_stall on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pickling Phase

EVENT = {
    "id": "food_pickling_phase",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pickling Phase",
    "description": (
        "Three weeks ago you decided to pickle things. Now there are "
        "eleven jars on the worktop, all gently bubbling, none of them labelled.\n\n"
        "One jar has started to lean. You are fairly sure it is not supposed to do that."
    ),
    "options": [
        {
            "label": "Taste them all",
            "description": "Scientific. Brave. Slightly daft.",
            "critical_success": "Every jar is perfect. You taste a pickled beetroot so good you consider quitting everything to pickle full time.",
            "success": "Most jars are delicious. The leaning one tastes of onions and triumph.",
            "mild_success": "Four jars are very good, six are fine and one is just vinegar.",
            "mild_failure": "You taste the leaning jar first. Your face does something it has never done before.",
            "failure": "Nine jars in, your mouth is a furnace of vinegar and you cannot taste anything for two days.",
            "critical_failure": "You taste the jar nobody remembers making. You go pale, then green, then perfectly preserved. You will keep for years, but not alive.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"health": "-M"},
            "deadly": "Tasted the jar with no label",
        },
        {
            "label": "Give them away as gifts",
            "conduct": "kind",
            "description": "Handwritten labels. Ribbons. Mystery.",
            "critical_success": "Everyone adores the gifts. Your aunt demands a regular supply and tells the whole family you are very talented.",
            "success": "The jars go down well. People say 'ooh, homemade' in the voice reserved for homemade things.",
            "mild_success": "A few jars are politely accepted and one is given to someone else within the hour.",
            "mild_failure": "Your friend holds the jar at arm's length and says she will 'save it for a special occasion'.",
            "failure": "A friend opens hers on the bus. The smell clears two rows of seats and you hear about it.",
            "critical_failure": "A jar bursts in someone's handbag. You are no longer on the gift list for anything.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "food_salt_for_sugar"}]},
                    "success": "People remember the salt cake and accept the jar bravely. It's delicious. You are forgiven.",
                    "failure": "'Is it salt again?' asks a friend, and opens it on the bus to check. Two rows clear.",
                },
            ],
        },
        {
            "label": "Seal the cupboard and walk away",
            "description": "Some experiments end here.",
            "critical_success": "Months later you find the jars transformed into something wonderful, and you take credit with great dignity.",
            "success": "The cupboard stays shut. The leaning stops. You sleep soundly.",
            "mild_success": "You hear gentle glooping at night, but the door holds and you eventually stop caring.",
            "mild_failure": "The cupboard door keeps swinging open on its own. You wedge a chair against it.",
            "failure": "A lid pops at three in the morning. You lie awake waiting for the next one.",
            "critical_failure": "Every lid goes off at once. You spend the next day scrubbing beetroot off the ceiling.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell them at a market stall",
            "description": "Home-made, in small amounts. Probably legal.",
            "critical_success": "A food blogger calls your pickles 'very brave'. The stall sells out by lunchtime and you take orders for next month.",
            "success": "You sell most of the jars at a price you invented on the spot.",
            "mild_success": "You sell four jars and swap three more for a candle.",
            "mild_failure": "Business is slow. A man spends twenty minutes explaining how he would have done it better.",
            "failure": "You sell one jar, at cost, to someone who clearly felt sorry for you.",
            "critical_failure": "The market inspector sniffs a jar and calls it 'a problem'. You lose the money you paid for the stall, and your pride.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
            "critical_failure_effects": {"money": -110},
        },
    ],
}
