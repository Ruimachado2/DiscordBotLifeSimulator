# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_rare_tin_of_beans [money_madness/tin_of_beans_auction.py]: sell_it_to_the_rude_one on a win (in 5 to 12 days)
# --- End of story links ---

# The rude collector who bought the old tin of beans has opened it.

EVENT = {
    "id": "money_rude_one_calls",
    "stages": ["young_adult", "adult", "senior"],
    "title": "He Opened the Tin",
    "description": "A message from the rude man off the forum, the one you sold your 1987 beans to in a car park. It is all in capitals.\n\nHE OPENED THE TIN. THERE IS SOMETHING IN IT WITH THE BEANS. HE WANTS YOU TO COME AND SEE.",
    "after": {
        "event": "money_rare_tin_of_beans",
        "option": "sell_it_to_the_rude_one",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Go and see",
            "description": "Same car park.",
            "critical_success": "It's a gold ring from the canning line. He is a changed man and insists you have half its value.",
            "success": "It's a plastic figure of the mascot, worth a fortune. He splits it with you and nearly says thank you.",
            "mild_success": "It's a money-off coupon from 1987. You both look at it for a long time.",
            "mild_failure": "He only wanted someone to see him eat them.",
            "failure": "There's nothing there but beans, and he wants a refund.",
            "critical_failure": "He wants a refund, plus petrol, plus emotional damage, and brings his brother.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Block him",
            "description": "A sale is a sale.",
            "critical_success": "You block him and sleep beautifully. A week later the forum bans him for bean fraud.",
            "success": "Blocked. You never find out, and you're fine with that. Mostly.",
            "mild_success": "Blocked. You wonder about it in the bath.",
            "mild_failure": "He makes a new account. It is also all capitals.",
            "failure": "He posts your name on the forum as THE BEAN PERSON.",
            "critical_failure": "He turns up at your door holding the open tin. It has been in his car all week.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Tell him it was always like that",
            "description": "A limited edition. Very rare.",
            "critical_success": "He believes you so completely that he buys every other tin in your cupboard, at collector prices.",
            "success": "He goes quiet, then posts it proudly as 'the only one'. Everyone's happy.",
            "mild_success": "He half believes you, which is enough.",
            "mild_failure": "He asks for a certificate. You make one in biro.",
            "failure": "He knows more about beans than you do. It's humiliating.",
            "critical_failure": "He sends your biro certificate to a solicitor who also collects tins.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
    ],
}
