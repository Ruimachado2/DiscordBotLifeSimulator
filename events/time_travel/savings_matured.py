# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   y1987_savings_book [year_1987/savings_book.py]: open_an_account_in_your_own_name on a win (in 3 to 8 days)
# --- End of story links ---

# The account opened in y1987_savings_book, all grown up.

EVENT = {
    "id": "time_savings_matured",
    "title": "The Little Blue Book",
    "once": True,
    "conditions": {"flags": ["escaped_1987"]},
    "after": {
        "event": "y1987_savings_book",
        "option": "open_an_account_in_your_own_name",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "description": "You find the little blue savings book in your coat pocket. The Friendly & Provincial is a phone shop now, but its last cashier still sits at a small desk at the back, next to a gigantic rubber plant.\n\n'Oh good,' she says. 'It's you. I've been doing your sums.'",
    "options": [
        {
            "label": "Cash it all in",
            "description": "Twelve per cent. Yes, really.",
            "critical_success": "She counts it out twice, then a third time because she enjoyed it. She gives you the squirrel poster too.",
            "success": "It's a proper sum. She stamps the book CLOSED and looks quite moved.",
            "mild_success": "There were some fees. There were quite a few fees. You still come out ahead.",
            "mild_failure": "It was twelve per cent until 1988. You get your money back, and a mint sweet.",
            "failure": "The rubber plant has eaten the ledger. She's able to offer you a leaf and a few coins.",
            "critical_failure": "It was all moved into a fax machine company. You owe her for the stamp.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {
                "critical_success": "+XL",
                "success": "+L",
                "mild_success": "+M",
                "mild_failure": "+XS",
                "failure": "+XS",
            },
            "money_lost": {"critical_failure": "-XS"},
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Split it with the cashier",
            "description": "She waited longer than you did.",
            "critical_success": "She has been hoping to retire since the squirrel. She hugs you, and the rubber plant, and hands you your half in a ribbon.",
            "success": "She's speechless. You leave with a decent sum and a cutting from the plant.",
            "mild_success": "She takes a little and says it's plenty.",
            "mild_failure": "She says it's against policy, and spends an hour finding you the policy.",
            "failure": "She thinks it's a test, and calls head office. Head office is the plant.",
            "critical_failure": "The phone shop overhears, and would like a share for the floor space.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+M", "mild_success": "+S"},
        },
        {
            "label": "Leave it where it is",
            "description": "Imagine what it'll be by the time you're old.",
            "critical_success": "She nods with deep approval, and pays you a loyalty bonus nobody has claimed since 1990.",
            "success": "She stamps the book. You feel like a person with a plan.",
            "mild_success": "She says 'very wise', and looks at the clock.",
            "mild_failure": "You think about it all the way home, and all night.",
            "failure": "The phone shop is becoming a vape shop. She isn't sure what they'll do about the desk.",
            "critical_failure": "You leave the book on the bus. It's going to somebody else's future.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
