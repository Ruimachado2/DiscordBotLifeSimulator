# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_shadow_wages [money_madness/shadow_wages.py]: rent_out_your_shadow on a win (in 4 to 10 days)
# --- End of story links ---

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
            "critical_success": (
                "A wellness guru declares your jars 'life-changing' and "
                "orders a lorryload. You hire your cousin to stand on the "
                "hill and breathe in the right direction."
            ),
            "success": (
                "Your 'Artisanal Breath of the Peaks' sells out at the "
                "farmers' market. A food critic calls it 'crisp, with notes "
                "of bus'. You're back in business."
            ),
            "mild_success": (
                "You sell eleven jars, mostly to tourists who think it's a "
                "joke. It is a joke. You still make enough for a sandwich."
            ),
            "mild_failure": (
                "A customer complains the air has gone stale and wants a "
                "refund. You refund them in fresh air, which they find "
                "unconvincing."
            ),
            "failure": (
                "A customer opens a jar and is hit by the unmistakable smell "
                "of the kebab shop. Trading Standards confiscate your entire "
                "stock of air."
            ),
            "critical_failure_effects": {"social": -20, "stress": 25},
            "critical_failure": (
                "A jar bursts in the summer heat and releases pure bus fumes "
                "across the market. The fire brigade attend. A pensioner "
                "faints into the cheese stall."
            ),
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_get_rich_scheme",
                                "option": "sell_bottled_mountain_air",
                            }
                        ]
                    },
                    "success": "The second vintage of 'Breath of the Peaks' sells out. The food critic says it has matured.",
                    "failure": "A customer from last time recognises your stall and opens a jar in front of the queue. Kebab.",
                }
            ],
        },
        {
            "label": "Rent out your shadow",
            "description": "Shade on demand. Very eco-friendly.",
            "critical_success": (
                "A heatwave hits and a film crew hires your shadow to cool "
                "down a sweating celebrity. You're paid in cash, ice lollies "
                "and a very sincere handshake."
            ),
            "success": (
                "It's the hottest week of the year and you're fully booked. "
                "You stand next to sunbathers for cash. A rival starts a "
                "'premium umbrella' business and loses."
            ),
            "mild_success": (
                "The sun comes out for exactly one afternoon. You shade a "
                "single sunbather for an hour and earn enough for the bus "
                "home."
            ),
            "mild_failure": (
                "Your only customer complains that your shadow keeps moving "
                "and leaves without paying. You get mild sunburn on one ear."
            ),
            "failure": (
                "It rains for nine days straight. Nobody needs shade. You "
                "stand on a street corner pointing at your shadow for three "
                "hours before realising you don't have one."
            ),
            "critical_failure": (
                "A council officer fines you for running a shade business "
                "without a licence. Then a cloud parks over the town for a "
                "month."
            ),
            "checks": {"health": 1},
            "effects": {"money": "+S", "health": "+S", "stress": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Train pigeons as couriers",
            "description": "Faster than post, cheaper than vans.",
            "critical_success": (
                "Your pigeons deliver 400 parcels by lunchtime without "
                "landing on a single bishop. A logistics giant buys a stake "
                "in your flock."
            ),
            "success": (
                "Your pigeon fleet delivers 40 parcels on day one. Only one "
                "was dropped on a bishop. Investors are interested and you "
                "make your first real profit."
            ),
            "mild_success": (
                "The pigeons deliver everything, but only to the bakery. Half "
                "your customers have to collect their parcels next to the "
                "croissants. A modest profit."
            ),
            "mild_failure": (
                "The pigeons deliver every parcel, but each one has been "
                "pecked open and tastefully rearranged. You refund most of "
                "them and keep the bread."
            ),
            "failure": (
                "The pigeons unionise immediately and demand bread-based "
                "pensions. They deliver every parcel to the same park bench. "
                "You are now being sued by a man called Clive."
            ),
            "critical_failure_effects": {"happiness": -25},
            "critical_failure": (
                "The pigeons stage a coup, seize your whiteboard and run the "
                "company themselves. They fire you by dropping a letter on "
                "your head from a great height."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+L", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"money": "-S", "stress": 15},
        },
        {
            "label": "Write a book on getting rich",
            "description": "You're broke, but they don't know that.",
            "critical_success": (
                "'Rich Thoughts for Poor People' tops the charts and gets a "
                "film deal. You go on daytime telly to explain money, and for "
                "once you actually have some."
            ),
            "success": (
                "'Rich Thoughts for Poor People' becomes a surprise "
                "bestseller. The irony is not lost on anyone, least of all "
                "your bank manager, who buys three copies."
            ),
            "mild_success": (
                "The book sells a few hundred copies, mostly to people who "
                "think it's a cookbook. The royalties cover your printer ink. "
                "Just."
            ),
            "mild_failure": (
                "A publisher accepts the book, then asks you to turn it into "
                "a colouring book. It sells badly, but your neighbour likes the "
                "pictures."
            ),
            "failure": (
                "The book is three pages long and the third page just says "
                "'idk'. It sells one copy. To your neighbour. She wants a refund."
            ),
            "critical_failure": (
                "A newspaper reveals the author of 'Rich Thoughts for Poor "
                "People' has 4p in the bank. Your neighbour reviews the book on "
                "national radio. Zero stars."
            ),
            "conditions": {"intelligence": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "intelligence": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "debt_advice"}]},
                    "success": "'From Red Letters to Rich Thoughts' is a surprise bestseller. The debt adviser buys two.",
                    "failure": "Chapter one is about the drawer of red letters. There is no chapter two. It sells one copy, to the adviser.",
                }
            ],
        },
        {
            "label": "Ask Trevor for a Gherkin & Tonic franchise",
            "description": "Family discount.",
            "critical_failure": "The brine leaks through the floor. Trevor bills you for the lost pickle.",
            "failure": "Nobody on your street wants a pickle at 8 a.m.",
            "mild_failure": "You sell four jars, two of them to Trevor.",
            "mild_success": "A folding table, a bow-tied gherkin and a steady little trade.",
            "success": "Your branch does so well that Trevor visits to take notes.",
            "critical_success": "Your branch outsells the original. Trevor weeps with pride and pays you to stop.",
            "conditions": {"happened": [{"event": "money_gherkin_and_tonic"}]},
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
