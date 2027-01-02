# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_goose_lodger_bills [goose_lodger/after_goose_lodger_bills.py]: send_everything_back on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The goose lodger has been spending.

EVENT = {
    "id": "goose_lodger_bills",
    "title": "Addressed to the Goose",
    "weight": 4,
    "conditions": {"flags": ["goose_lodger"]},
    "description": "A pile of envelopes has arrived. The goose has ordered a heated nest, forty kilos of premium seed and a film channel, all in your name. It's watching the channel now.",
    "options": [
        {
            "label": "Ask it to pay its share",
            "text_variants": [
                {
                    "conditions": {
                        "form": "vampire",
                    },
                    "mild_failure": "You remind it that it was never invited in. It reminds you that's your problem, not a goose's.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "admin_census_goose",
                            },
                        ],
                    },
                    "failure": "It reminds you, with a long look, of the biscuits you served on census day. It hands you a bill for 'hurt feelings'.",
                    "mild_failure": "It says something about the census and manners, and pays for one seed.",
                },
            ],
            "description": "Fair is fair.",
            "critical_success": "The goose lays down a golden egg, sighs and counts it as rent for the whole year.",
            "success": "It pays up in old coins from somewhere. You don't ask where.",
            "mild_success": "It offers one button and a chip. You take the chip.",
            "mild_failure": "It reads the bill, eats the bill and goes back to its film.",
            "failure": "It hands you a bill of its own, for 'keeping you company'.",
            "critical_failure": "It takes offence, orders a second heated nest and charges it to you.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S", "stress": 15},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Send everything back",
            "description": "Every last seed.",
            "critical_success": "You return the lot and the shop refunds you twice by mistake.",
            "success": "Back it all goes. The goose sulks, but your money is safe.",
            "mild_success": "Most of it goes back. You're stuck with the nest.",
            "mild_failure": "The shop won't take back opened seed. It's all opened.",
            "failure": "You miss the return date by a day and pay a fee on top.",
            "critical_failure": "The goose orders it all again while you're at the post office.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Watch the film with it",
            "description": "You're paying for it, after all.",
            "critical_success": "It's the best film you've ever seen, and the goose shares the seed. A lovely night.",
            "success": "You have a surprisingly nice evening. The goose only bites you once.",
            "mild_success": "The film is fine. The goose talks all the way through.",
            "mild_failure": "It's a four-hour documentary about bread.",
            "failure": "The goose takes the whole sofa and you watch from the floor.",
            "critical_failure": "You laugh at the wrong moment. The goose doesn't speak to you, and orders more channels.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15, "money": "-XS"},
        },
    ],
}
