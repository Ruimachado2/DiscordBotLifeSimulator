# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_lost_property_bin [swimming_baths/lost_property_bin.py]: dig_to_the_bottom on a win (in 2 to 8 days)
# May book:
#   then_swim_lost_property_bin [swimming_baths/then_swim_lost_property_bin.py]: sort_it_all_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows swim_lost_property_bin, when "dig_to_the_bottom" went well.

EVENT = {
    "id": "after_swim_lost_property_bin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "swim_lost_property_bin",
        "option": "dig_to_the_bottom",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Basket Remembers You",
    "description": "**You dug right to the bottom of the leisure centre's lost property basket and came up with something.** Word has got round, and the woman on the desk asks if you'd help her clear the whole lot.",
    "options": [
        {
            "label": "Sort it all out",
            "description": "Gloves on.",
            "critical_success": "You reunite forty towels with their owners and the centre gives you a free season of swims and a small cash thank-you.",
            "success": "A tidy basket at last. You're given a voucher and a cheer.",
            "mild_success": "You sort half before the smell wins.",
            "mild_failure": "You make three piles: damp, damper and unknown.",
            "failure": "A snorkel tangle takes the whole afternoon and part of your hair.",
            "critical_failure": "The basket slowly fills again behind you, faster than you can empty it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hold a lost property auction",
            "description": "Somebody might want that one sock.",
            "critical_success": "Bidding goes wild for a single armband, and you share a nice pile of money with the baths.",
            "success": "A merry little auction. Somebody pays real money for a flipper.",
            "mild_success": "You sell some goggles, then their owner turns up.",
            "mild_failure": "Only one thing sells: an empty crisp packet, to one of your own helpers.",
            "failure": "The owners arrive all at once and are not happy.",
            "critical_failure": "You auction the lifeguard's whistle. With the lifeguard still attached.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Just have a swim",
            "description": "You've done your bit.",
            "critical_success": "The pool is empty and warm, and you swim like a seal.",
            "success": "Ten happy lengths and your own towel on the side.",
            "mild_success": "A nice swim, mostly avoiding a floating plaster.",
            "mild_failure": "It's aqua aerobics, and you're swept into it.",
            "failure": "The water is freezing and you pretend otherwise.",
            "critical_failure": "You come out to find your own clothes in the basket, already claimed.",
            "effects": {"fitness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
