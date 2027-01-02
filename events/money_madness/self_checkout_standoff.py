# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_self_checkout_standoff [money_madness/after_money_self_checkout_standoff.py]: walk_away_leaving_the_basket on a loss (in 2 to 8 days)
#   after_money_self_checkout_standoff_well [money_madness/after_money_self_checkout_standoff_well.py]: walk_away_leaving_the_basket on a win (in 2 to 8 days)
# --- End of story links ---

# The Self-Checkout Standoff

EVENT = {
    "id": "money_self_checkout_standoff",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Self-Checkout Standoff",
    "description": (
        "The self-checkout machine says there is an UNEXPECTED ITEM IN THE BAGGING AREA. The item is your shopping. "
        "You take it out. It says PLEASE PLACE THE ITEM IN THE BAGGING AREA.\n\n"
        "A light is flashing over your head and the one assistant is on her lunch."
    ),
    "options": [
        {
            "label": "Argue with the machine",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wanted_self_checkout",
                                "option": "fix_the_machine_yourself",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The machine remembers being whacked. It lets you pay at once, very politely.",
                    "failure": "The machine remembers being whacked. It asks you to wait for assistance, and takes its time sending for any.",
                }
            ],
            "description": "Use your firmest voice.",
            "critical_success": "The machine gives in, beeps happily and prints a money-off ticket with a small sorry face.",
            "success": "After a bit of shouting, the machine gives in and lets you pay.",
            "mild_success": "It goes through, though you feel a bit silly in front of the queue.",
            "mild_failure": "It says 'thank you for shopping' in a way that sounds like sarcasm.",
            "failure": "The machine asks you to wait for assistance, and the assistance is a long way off.",
            "critical_failure": "The machine begins to read out your whole basket in a loud voice, including the embarrassing bits.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Scan it all again, slowly",
            "description": "Treat it as a calm ritual.",
            "critical_success": "The machine calms down, the receipt prints, and a stranger nods with respect.",
            "success": "Each beep falls into rhythm and you pay in peace.",
            "mild_success": "It works on the third try, and you do feel very calm.",
            "mild_failure": "It works, but you have scanned the bananas as organic ones, so you pay extra.",
            "failure": "You scan the cheese twice and pay for two cheeses.",
            "critical_failure": "You scan the wrong barcode and a large frozen turkey appears on your bill.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "-S", "money": "-S"},
        },
        {
            "label": "Wait for a human",
            "description": "She will be back from lunch eventually.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "meltdown_self_checkout"}]},
                    "success": "She knows you from the day of the bagging area, and is at your side before the light has flashed twice. One tap. Everything works.",
                    "mild_success": "She spots you from the far end of the shop, remembers, and approaches slowly with her palms out. You pay.",
                    "failure": "She sees who it is, remembers the bagging area and goes to fetch a manager before anything has even happened.",
                },
            ],
            "critical_success": "The assistant returns, waves her magic card and chats to you about her holiday.",
            "success": "She returns, taps once, and everything works. You chat about biscuits.",
            "mild_success": "It takes ten minutes, and you read the whole side of a cereal box.",
            "mild_failure": "The queue behind you grows and one man starts to hum in a scary way.",
            "failure": "She returns, but needs a manager, who needs a key, who is at the other shop.",
            "critical_failure": "You wait for forty minutes and your ice cream is now soup.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "stress": "+S"},
        },
        {
            "label": "Walk away, leaving the basket",
            "description": "Dignity matters more than dinner.",
            "critical_success": "You eat at a cafe next door, and a stranger pays for your pie because they saw the whole thing.",
            "success": "You leave politely and have a nicer, cheaper meal somewhere else.",
            "mild_success": "You are hungry but feel oddly free.",
            "mild_failure": "You are hungry and a bit smug, which is not a filling combination.",
            "failure": "You have to go to the next shop, and it has the same machines.",
            "critical_failure": "You walk out and the alarm goes off, because the basket was still tagged to you.",
            "checks": {"social": 1, "stress": 1},
            "effects": {"happiness": "+S", "money": "-S"},
        },
    ],
}
