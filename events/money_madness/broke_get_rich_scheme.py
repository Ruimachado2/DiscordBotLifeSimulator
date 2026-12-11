# The Get-Rich-Quick Scheme

EVENT = {
    "id": "money_get_rich_scheme",
    "conditions": {"money": {"max": 25}},
    "title": "The Get-Rich-Quick Scheme",
    "description": (
        "Your bank account is so empty it echoes. Lying awake at 4 a.m., "
        "you are struck by a series of brilliant, terrible ideas.\n\n"
        "By sunrise you have a plan, a whiteboard full of arrows, and a "
        "business card that says 'CEO' in glitter pen."
    ),
    "options": [
        {
            "label": "Sell bottled 'mountain air'",
            "description": "It's from the hill behind the bus stop.",
            "success": (
                "Your 'Artisanal Breath of the Peaks' sells out at the "
                "farmers' market. A food critic calls it 'crisp, with notes "
                "of bus'. You're back in business."
            ),
            "failure": (
                "A customer opens a jar and is hit by the unmistakable smell "
                "of the kebab shop. Trading Standards confiscate your entire "
                "stock of air."
            ),
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+S"}
        },
        {
            "label": "Rent out your shadow",
            "description": "Shade on demand. Very eco-friendly.",
            "success": (
                "It's the hottest week of the year and you're fully booked. "
                "You stand next to sunbathers for cash. A rival starts a "
                "'premium umbrella' business and loses."
            ),
            "failure": (
                "It rains for nine days straight. Nobody needs shade. You "
                "stand on a street corner pointing at your shadow for three "
                "hours before realising you don't have one."
            ),
            "checks": {"health": 1},
            "effects": {"money": "+S", "health": "+S", "stress": "-S"}
        },
        {
            "label": "Train pigeons as couriers",
            "description": "Faster than post, cheaper than vans.",
            "success": (
                "Your pigeon fleet delivers 40 parcels on day one. Only one "
                "was dropped on a bishop. Investors are interested and you "
                "make your first real profit."
            ),
            "failure": (
                "The pigeons unionise immediately and demand bread-based "
                "pensions. They deliver every parcel to the same park bench. "
                "You are now being sued by a man called Clive."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+L", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"}
        },
        {
            "label": "Write a book on getting rich",
            "description": "You're broke, but they don't know that.",
            "success": (
                "'Rich Thoughts for Poor People' becomes a surprise "
                "bestseller. The irony is not lost on anyone, least of all "
                "your bank manager, who buys three copies."
            ),
            "failure": (
                "The book is three pages long and the third page just says "
                "'idk'. It sells one copy. To your nan. She wants a refund."
            ),
            "conditions": {"intelligence": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "intelligence": "+S", "happiness": "+S"}
        }
    ]
}
