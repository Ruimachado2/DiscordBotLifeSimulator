# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_price_match_promise [money_madness/after_money_price_match_promise.py]: make_a_scene on a win (in 2 to 8 days)
#   after_money_price_match_promise_badly [money_madness/after_money_price_match_promise_badly.py]: make_a_scene on a loss (in 2 to 8 days)
# --- End of story links ---

# The Price Match Promise

EVENT = {
    "id": "money_price_match_promise",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Same Price Promise",
    "description": (
        "You bought a toaster for forty pounds. Ten minutes later, on your phone, you see the same toaster for thirty-four pounds in a shop two streets away. The first shop has a big sign saying WE WILL MATCH ANY PRICE.\n\nNow you are standing at their counter, holding your receipt and feeling a bit shy."
    ),
    "options": [
        {
            "label": "Politely ask for the six pounds",
            "description": "It is on the sign, after all.",
            "critical_success": "The assistant gives you the six pounds, a ten per cent coupon and a respectful nod.",
            "success": "A short form, a stamp and six pounds come back to you. It feels brilliant.",
            "mild_success": "They match the price but take a pound off for 'processing'.",
            "mild_failure": "They agree, but only give you six pounds to spend in that shop, which you don't want.",
            "failure": "The other shop's price is 'online only' and does not count, which is not on the sign.",
            "critical_failure": "The other price was a misprint and you are now known to the staff as 'Toaster'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "A short form, a stamp and six pounds. Back home, Crumbles wants to know why there is another toaster. You have some explaining to do.",
                    "failure": "The price is 'online only'. You go home with the new toaster and Crumbles won't look at either of you.",
                }
            ],
        },
        {
            "label": "Make a scene",
            "description": "A promise is a promise.",
            "critical_success": "A crowd forms, a manager panics and you leave with the money, the toaster and a free bread bin.",
            "success": "The noise works. You are given the six pounds just to stop the shouting.",
            "mild_success": "They match the price, and your ears are still ringing from your own shouting.",
            "mild_failure": "You get the money, but a child stares at you for the whole queue.",
            "failure": "Security is called, and a man twice your size tells you to calm down.",
            "critical_failure": "You are banned from the shop, which is a bit extreme over a toaster.",
            "checks": {"social": 1, "stress": 1},
            "effects": {"stress": "+S", "social": "-S"},
            "money_gained": {
                "mild_failure": 6,
                "mild_success": 6,
                "success": 6,
                "critical_success": 6,
            },
        },
        {
            "label": "Take it back and buy it cheaper",
            "key": "return_it_and_buy_it_cheaper",
            "description": "Do it the long way round.",
            "critical_success": "You get a full refund, buy the cheaper toaster and spot a voucher on the way out.",
            "success": "A walk, a refund and a cheaper toaster. A very tidy afternoon.",
            "mild_success": "It works, though it costs you an hour and a mild bus fare.",
            "mild_failure": "The cheaper shop has sold out. You buy a different toaster at full price.",
            "failure": "You return the toaster and then find the cheaper one is a different model with only one slot.",
            "critical_failure": "You leave both shops with nothing and have toast, sadly, only in spirit.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "+S", "fitness": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "success": "You swap it for the cheaper one. Somewhere at home, Crumbles sees the bag and clicks ominously.",
                    "failure": "The cheaper one is already on Crumbles's side. You can tell from the way it sits there.",
                }
            ],
        },
        {
            "label": "Let it go",
            "description": "Six pounds is not worth the fuss.",
            "critical_success": "You feel very calm, and the first toast from the new toaster is perfect.",
            "success": "You walk home with the toaster and a sense of peace, and the toast is fine.",
            "mild_success": "You do not feel great about it, but the toaster does work.",
            "mild_failure": "Every time you use it, you remember the six pounds.",
            "failure": "A friend buys the same toaster for thirty pounds and tells you, kindly, several times.",
            "critical_failure": "The toaster burns your first slice and the receipt blows out of the window.",
            "checks": {"happiness": 1, "stress": 1},
            "effects": {"stress": "-S", "money": "-S"},
        },
    ],
}
