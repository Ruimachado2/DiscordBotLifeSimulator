# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_crisis_car_boot_sale [crisis/after_crisis_car_boot_sale.py]: sell_some_old_bits_and_bobs on a loss (in 2 to 8 days)
# --- End of story links ---

# The Car Boot Sale: a way out of the running costs that keep a broke
# character sinking. Shop items cost money every day (the car, the hot
# tub, the gym, the season ticket), and nothing else lets you get rid of
# them. A success sells the item; a failure means nobody buys it.

EVENT = {
    "id": "crisis_car_boot_sale",
    "conditions": {"money": {"max": -25}},
    "weight": 3,
    "title": "The Car Boot Sale",
    "description": (
        "The bank has sent a letter in red ink, and a second one in a "
        "darker red. On Sunday there's a car boot sale in the leisure "
        "centre car park.\n\n"
        "You look around at your things. Some of them cost you money "
        "every single day."
    ),
    "options": [
        {
            "label": "Sell the car",
            "description": "No more petrol, insurance or parking tickets.",
            "critical_success": "A collector falls in love with the dent in the bumper and pays far more than the car is worth. You wave the car off with only a little tear.",
            "success": "A nice couple buy the car for a fair price. No more petrol, insurance or parking fines.",
            "mild_success": "A man gets the car after making you lower the price twice. It's gone, and so are its running costs.",
            "mild_failure": "Everyone who looks at the car asks about the noise it makes. Nobody buys it.",
            "failure": "A buyer takes it for a test drive, brings it back with less petrol and says no thanks.",
            "critical_failure": "The car won't start in the car park. You spend the sale pushing it home.",
            "conditions": {"flags": ["item_car"]},
            "checks": {"social": 1},
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-item_car"]},
        },
        {
            "label": "Sell the hot tub",
            "description": "It's lovely. It also eats electricity.",
            "critical_success": "Two neighbours both want the hot tub and keep offering more money. The winner carries it away and you finally see your lawn again.",
            "success": "The hot tub goes to a man with a very big van. Your electricity bill sighs with relief.",
            "mild_success": "You sell the hot tub for less than you hoped, but it's gone, and so is the humming.",
            "mild_failure": "Lots of people want to sit in the hot tub. Nobody wants to buy it.",
            "failure": "A buyer agrees a price, then can't lift it, then leaves. The hot tub stays.",
            "critical_failure": "The hot tub springs a leak in the car park and floods three stalls. Nobody buys it, and you buy everyone a new tablecloth.",
            "conditions": {"flags": ["item_hot_tub"]},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "+M", "stress": "-XS"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["-item_hot_tub"]},
        },
        {
            "label": "Sell the gaming PC",
            "description": "The lights on it are very pretty. Rent is prettier.",
            "critical_success": "A teenager pays you in cash and throws in a hand-written thank-you card. You feel oddly free, and you see the sun again.",
            "success": "The gaming PC goes to a very excited student. You go outside and remember what birds sound like.",
            "mild_success": "You sell the PC, minus the keyboard, which you keep for sentimental reasons.",
            "mild_failure": "Nobody wants a computer with a sticker of a wizard on it. You take it home.",
            "failure": "A buyer argues about the price for an hour and then wants it delivered. You give up.",
            "critical_failure": "You spend the whole sale showing buyers your best game, win every match, and sell nothing at all.",
            "conditions": {"flags": ["item_gaming_pc"]},
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-item_gaming_pc"]},
        },
        {
            "label": "Cancel the gym and the season ticket",
            "description": "Ring the call centres. Be strong.",
            "critical_success": "Both call centres say yes at once, and the gym even refunds last month. The monthly payments stop.",
            "success": "After forty minutes of hold music, both are cancelled. The money stops leaving every day. Big Winston sends a very sad, very kind text.",
            "mild_success": "You get through, eventually, and cancel everything. The hold music will haunt you, but it's done.",
            "mild_failure": "The gym says you can only cancel in person, on the third Tuesday, by pigeon. You keep paying.",
            "failure": "The season ticket office talks you into staying 'for the team'. You keep paying for both.",
            "critical_failure": "You ring to cancel and somehow upgrade both to the premium package. You hang up very quietly.",
            "conditions": {"flags": ["item_gym", "item_season_ticket"]},
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"failure": "-S", "mild_failure": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["-item_gym", "-item_season_ticket"], "rep": {"gym_chads": "-2"}},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Sell some old things",
            "key": "sell_some_old_bits_and_bobs",
            "description": "Lamps, mugs, a bread maker you used once.",
            "critical_success": "A dealer spots that your ugly old vase is actually rather rare. You go home with a pocket full of money and no vase.",
            "success": "Lamps, mugs and the bread maker all find new homes. It's good money for a Sunday morning.",
            "mild_success": "You sell enough mugs to buy lunch, and a bit more besides.",
            "mild_failure": "You sell one mug, then buy someone else's lamp. You're slightly worse off and you have a lamp.",
            "failure": "It rains all morning. You sell nothing and get very damp.",
            "critical_failure": "A gust of wind takes your whole table. You chase a bread maker across the car park.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+XS"},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_car_boot_curse",
                            },
                        ],
                    },
                    "success": "Last time you were at a car boot sale you came home with a cursed clown. This time you only sell. You earn a decent amount this morning.",
                    "mild_success": "Business is slow. You keep your eyes firmly off the stall with the porcelain on it.",
                    "failure": "It rains. You pack up early, and count your things twice to make sure there's nothing extra.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_car_boot_haggle",
                                "option": "haggle_doreen_down",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Doreen has the table next to yours. She has not forgotten losing to you over a price, and sends every customer your way to watch you suffer. You sell the lot.",
                    "mild_success": "Doreen buys a mug off you, after ten minutes arguing about the price. She says it's important.",
                    "failure": "Doreen has the table next to yours and sells everything cheaper than you. She calls it a rematch.",
                },
            ],
        },
        {
            "label": "Stay in bed and ignore the letters",
            "description": "The car boot sale starts at six. That's not a real time.",
            "critical_success": "You sleep in, and wake up to find the second red letter was meant for next door. What luck.",
            "success": "You have a lie-in. The letters are still there, but you feel a bit better.",
            "mild_success": "You stay in bed and make a list of things to sell next time. It's a start.",
            "mild_failure": "You stay in bed, but you can't stop thinking about the letters.",
            "failure": "A third letter arrives. It's in capital letters.",
            "critical_failure": "You hide under the duvet when the doorbell goes. It was someone wanting to pay good money for your old lamp.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
