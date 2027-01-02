# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_self_checkout_standoff [money_madness/self_checkout_standoff.py]: walk_away_leaving_the_basket on a loss (in 2 to 8 days)
# May book:
#   then_money_self_checkout_standoff [money_madness/then_money_self_checkout_standoff.py]: make_peace_with_the_machine on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_self_checkout_standoff, when "walk_away_leaving_the_basket" went badly.

EVENT = {
    "id": "after_money_self_checkout_standoff",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_self_checkout_standoff",
        "option": "walk_away_leaving_the_basket",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Basket Remembers",
    "description": "Walking out on your basket at the self-checkout **did not turn out well**. Now you need milk, and the only place open is that very shop. The machine blinks as you come in.",
    "options": [
        {
            "label": "Make peace with the machine",
            "description": "Pat it. Speak softly.",
            "critical_success": "It plays a little tune and prints you a voucher worth having.",
            "success": "Every item goes through first time.",
            "mild_success": "It lets you pay, after one sulky beep.",
            "mild_failure": "It asks for assistance before you have touched it.",
            "failure": "It says UNEXPECTED PERSON IN THE BAGGING AREA.",
            "critical_failure": "It charges you for the basket you left, in full.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Queue for a human",
            "description": "However long it takes.",
            "critical_success": "The assistant calls you a proper customer and slips you the last warm pasty.",
            "success": "A pleasant chat and no beeping at all.",
            "mild_success": "It takes a while, but the milk is yours.",
            "mild_failure": "Her till roll runs out at your turn.",
            "failure": "She remembers the basket you left behind and mentions it.",
            "critical_failure": "She tells the whole queue about every basket you have ever had.",
            "effects": {"social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Walk to the farm for milk",
            "description": "No machines. Just cows.",
            "critical_success": "A glorious walk, fresh milk and a free wedge of cheese. You feel reborn.",
            "success": "A quick walk and very good milk.",
            "mild_success": "The milk is warm, but so are you.",
            "mild_failure": "It rains on the way there and on the way back.",
            "failure": "A cow follows you home and drinks your tea.",
            "critical_failure": "You fall in the yard and come home with no milk and one shoe.",
            "effects": {"fitness": "+M", "health": "+XS"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
    ],
}
