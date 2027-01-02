# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_self_checkout_standoff [money_madness/after_money_self_checkout_standoff.py]: make_peace_with_the_machine on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_self_checkout_standoff, when "make_peace_with_the_machine" went badly.

EVENT = {
    "id": "then_money_self_checkout_standoff",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_self_checkout_standoff",
        "option": "make_peace_with_the_machine",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Machine Writes",
    "description": "Your peace talks with the self-checkout machine did not go well. A very long receipt has arrived by post. It says: **WE NEED TO TALK**.",
    "options": [
        {
            "label": "Go and sort it out",
            "key": "go_and_have_it_out",
            "description": "Face the machine",
            "critical_success": "You calm it down. It prints you lots of vouchers and plays a tune as you leave.",
            "success": "It scans everything sweetly. All is forgiven.",
            "mild_success": "It accepts you, with one suspicious beep.",
            "mild_failure": "It asks you to remove an item you haven't got.",
            "failure": "It calls for assistance over the loudspeaker.",
            "critical_failure": "It declares your whole self unexpected, and charges you by weight.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Complain to the manager",
            "description": "Go to the boss",
            "critical_success": "The manager is very embarrassed, switches it off to rest and gives you a food basket.",
            "success": "A proper apology and a small voucher.",
            "mild_success": "He says he'll have a word with it.",
            "mild_failure": "He takes its side.",
            "failure": "The machine has already complained about you.",
            "critical_failure": "He shows you footage of you, loudly, in front of the queue.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
        },
        {
            "label": "Shop somewhere else",
            "description": "Bus to the next village",
            "critical_success": "The little village shop is wonderful, and the owner gives you free eggs and the local news.",
            "success": "A nice ride and friendly service.",
            "mild_success": "It costs more, but nothing beeps.",
            "mild_failure": "The bus is late both ways.",
            "failure": "The shop is shut for a funeral.",
            "critical_failure": "The only till there is the same machine's cousin, and it has heard.",
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-S"},
        },
    ],
}
