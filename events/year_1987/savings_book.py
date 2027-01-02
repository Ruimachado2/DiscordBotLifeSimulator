# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_savings_matured [time_travel/savings_matured.py]: open_an_account_in_your_own_name on a win (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# A pound in 1987 grows up: time_savings_matured follows a success.

EVENT = {
    "id": "y1987_savings_book",
    "title": "A Very Patient Bank",
    "place": "year_1987",
    "weight": 3,
    "once": True,
    "description": "The Friendly & Provincial has a poster of a squirrel in a tie. INTEREST AT TWELVE PER CENT, it says. YES, REALLY.\n\nThe cashier has a rubber stamp, a rubber plant and all the time in the world. So, now you think about it, have you.",
    "options": [
        {
            "label": "Open an account in your own name",
            "description": "Then go home and wait no time at all.",
            "critical_success": "The manager comes out to shake your hand. 'You'll thank yourself,' he says, and winks in a way you'll think about for years.",
            "success": "The cashier stamps a little blue book. You tuck it somewhere safe and try not to grin.",
            "mild_success": "She spells your name wrong, but only slightly. The book is stamped. It's probably fine.",
            "mild_failure": "She asks for proof of address. Yours hasn't been built.",
            "failure": "Your coins have the wrong face on them. She presses something under the desk.",
            "critical_failure": "You put your date of birth on the form. She checks it, then checks the calendar, then fetches the manager, who fetches a bigger manager.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell the cashier which shares to buy",
            "description": "Someone should do well out of this.",
            "critical_success": "She buys them that lunchtime. She'll have a villa by the nineties, and gives you her sandwich.",
            "success": "She writes it all down, thanks you and splits the petty cash with you.",
            "mild_success": "She buys one share, to be polite, and gives you a mint.",
            "mild_failure": "She's heard of computers. She thinks they won't last.",
            "failure": "You mix up two companies. One of them made fax machines.",
            "critical_failure": "A man in a camel coat overhears, buys the lot and buys the bank, and has you shown out.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Take a free pen and go",
            "description": "It's on a chain. The chain's quite long.",
            "critical_success": "The chain comes too, all eleven feet of it. It writes beautifully.",
            "success": "It comes away in your hand as if it had been waiting for you.",
            "mild_success": "You get the lid.",
            "mild_failure": "You reach the end of the chain, and stop, and so does the door.",
            "failure": "The rubber plant comes with it.",
            "critical_failure": "You pull down the counter, the poster and the squirrel. You're asked to pay for the squirrel.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
