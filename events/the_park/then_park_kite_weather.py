# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_park_kite_weather [the_park/after_park_kite_weather.py]: make_them_a_new_tail on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_park_kite_weather, when "make_them_a_new_tail" went well.

EVENT = {
    "id": "then_park_kite_weather",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_park_kite_weather",
        "option": "make_them_a_new_tail",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Tails to Order",
    "description": "**The new tail you made for the haddock kite** has been admired all over the top field. A woman with a very plain pike under her arm has been waiting by the gate to ask if you do tails.",
    "options": [
        {
            "label": "Make her a huge one",
            "key": "make_her_a_whopper",
            "description": "Lots and lots of ribbon",
            "critical_success": "The pike soars like nothing on earth and she presses a generous fee into your hand.",
            "success": "A handsome tail. She's thrilled.",
            "mild_success": "It flies, slightly to the left.",
            "mild_failure": "The pike now mostly goes in circles.",
            "failure": "You knot yourself to a bench.",
            "critical_failure": "The tail wraps round the haddock and both owners look at you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Teach her to tie one",
            "description": "A tail for life",
            "critical_success": "She takes to it so happily that a kite club forms on the spot, with you as president.",
            "success": "A sunny hour of bows and a new friend.",
            "mild_success": "She gets the knots, loses the ribbon.",
            "mild_failure": "You can't explain it without your hands, which are full.",
            "failure": "Your lesson blows away, literally.",
            "critical_failure": "You're both found by the park keeper, wrapped up like parcels.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Say you're one-fish only",
            "description": "An exclusive service",
            "critical_success": "She's so impressed by your standards that she doubles her offer just to be on a list. Deposit up front.",
            "success": "She respects that.",
            "mild_success": "She sighs and says the pike respects that.",
            "mild_failure": "She asks what makes a haddock so special.",
            "failure": "She calls you a fish snob.",
            "critical_failure": "The pike is flown pointedly over your head all afternoon.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-XS", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
