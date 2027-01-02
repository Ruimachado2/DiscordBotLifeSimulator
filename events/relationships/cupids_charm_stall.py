# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_cupids_charm_stall [relationships/after_rel_cupids_charm_stall.py]: buy_some_jam_and_move_on on a win (in 2 to 8 days)
# --- End of story links ---

# A rare way to get Cupid's Charm (CUPIDS_CHARM_FLAG in data/constants.py). It is never sold in the shop.

EVENT = {
    "id": "rel_cupids_charm_stall",
    "title": "The Arrow in the Tombola",
    "description": (
        "At the church fete, between the jam and the second-hand paperbacks, there's a prize draw with a sign: 'Every ticket wins.' The top prize is a tiny golden arrow, slightly chewed, on a bed of cotton wool.\n\n'Cupid's,' says the lady running it, as if that were a normal thing to say. 'He left it behind. Nobody's ever been able to lose with it.'"
    ),
    "weight": 0.3,
    "conditions": {"flags": ["-item_cupids_charm"]},
    "options": [
        {
            "label": "Buy a lot of tickets",
            "description": "Every ticket wins. Not every prize is the arrow.",
            "critical_success": "The very first ticket wins the arrow. The lady claps. A vicar nearby weeps a little. The charm is yours.",
            "success": "On the ninth ticket the arrow is yours, along with a jar of marmalade. The charm is yours.",
            "mild_success": "After a small fortune in tickets you win the arrow, and a doll with one eye. The charm is yours.",
            "mild_failure": "You win four jars of marmalade and a candle shaped like a hedgehog. No arrow.",
            "failure": "You win a hat. It doesn't fit anyone. No arrow.",
            "critical_failure": "You win every other prize on the table and have to carry it home in a wheelbarrow. No arrow, and no money.",
            "checks": {"money": 1},
            "effects": {"money": "-M"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["item_cupids_charm"]},
        },
        {
            "label": "Charm the prize draw lady",
            "key": "charm_the_tombola_lady",
            "description": "She's the one with the arrow, after all.",
            "critical_success": "She blushes, laughs and hands it over with a wink. 'Go on, then.' The charm is yours.",
            "success": "She likes you. The arrow goes into your pocket, with a small bag of fudge. The charm is yours.",
            "mild_success": "She rolls her eyes and gives it to you, mostly to make you go away. The charm is yours.",
            "mild_failure": "She's flattered, but the arrow is 'for the raffle'. You leave with fudge.",
            "failure": "She tells you that flirting at a church stall is 'not a good look'. People nod.",
            "critical_failure": "She turns out to be the vicar's mother. The vicar would like a word. No arrow.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": 15},
            "sets": {"flags": ["item_cupids_charm"]},
        },
        {
            "label": "Quietly pocket the arrow",
            "description": "Nobody's looking. Mostly the vicar.",
            "critical_success": "You slip it into your sleeve without a sound. The lady looks right at you and smiles. The charm is yours.",
            "success": "A quick, tidy swap with a pencil. The charm is yours.",
            "mild_success": "You get the arrow, but you also get the cotton wool, stuck to your cardigan. The charm is yours.",
            "mild_failure": "A child spots you and says 'Mum, that person is touching the arrow.' You put it back.",
            "failure": "The lady catches your hand and gives you a long, silent look. You buy a jam to make up for it.",
            "critical_failure": "You knock over the whole stall. Ten thousand raffle tickets and a very angry vicar. You are banned from the fete.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "sets": {"flags": ["item_cupids_charm"]},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Buy some jam and move on",
            "description": "Some prizes are too good to be true.",
            "critical_success": "The jam is the best you've ever had. You think about the arrow only twice that evening.",
            "success": "Nice jam. You wonder, once, about that arrow.",
            "mild_success": "It's fine jam. You never see the tombola again.",
            "mild_failure": "The jam is gooseberry. You think about the arrow all week.",
            "failure": "The jam was a mistake. So was walking away.",
            "critical_failure": "You find out the arrow went to the vicar. He has a date every night now. You get the jam.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_failure": "-XS",
                "failure": "-XS",
                "mild_failure": "-XS",
                "mild_success": "-XS",
                "success": "-XS",
                "critical_success": "-XS",
            },
        },
    ],
}
