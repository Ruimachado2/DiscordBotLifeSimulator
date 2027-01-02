# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_secret_santa_budget [work/after_work_secret_santa_budget.py]: make_something_yourself on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Secret Santa Budget

EVENT = {
    "id": "work_secret_santa_budget",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Secret Santa Budget",
    "description": (
        "The office Secret Santa has a strict limit of five pounds. You have drawn Brenda from accounts, "
        "a woman who has never been seen to enjoy anything. The slip says she likes 'nothing in particular'.\n\n"
        "Someone has already put a spreadsheet on the shared drive for tracking gifts."
    ),
    "options": [
        {
            "label": "Stick to the five pounds",
            "description": "Rules are rules.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_casual_friday",
                                "option": "full_medieval_armour",
                                "outcome": "success",
                            }
                        ]
                    },
                    "success": "A decent mug and a bar of chocolate. Brenda, whose horse once bowed to you, says 'hm', which is high praise.",
                    "failure": "Brenda unwraps a novelty pen and holds it like a small dead animal. She says her horse expected more of a knight.",
                },
            ],
            "critical_success": "Your five-pound candle makes Brenda smile for the first time in recorded history.",
            "success": "A decent mug and a bar of chocolate. Brenda says 'hm', which is high praise.",
            "mild_success": "It is a perfectly fine gift, and nobody remembers it by lunch.",
            "mild_failure": "The gift is a bit sad, and you can feel the room looking at it.",
            "failure": "Brenda unwraps a novelty pen and holds it like a small dead animal.",
            "critical_failure": "Your gift turns out to be the same one Brenda gave away last year, with the same tag.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "money": "-S"},
        },
        {
            "label": "Spend far more than that",
            "description": "Make Brenda's year.",
            "critical_success": "Brenda is moved to tears and promises, without being asked, to say nice things about you to the boss.",
            "success": "The gift is lovely, Brenda is thrilled, and the rest of the office is a bit jealous.",
            "mild_success": "Brenda is pleased but also suspicious, and asks what you want.",
            "mild_failure": "You overspend, and everyone else's gift looks cheap by comparison.",
            "failure": "The office feels awkward, and you receive a pencil sharpener from your own Secret Santa.",
            "critical_failure": "The spreadsheet is updated to say 'budget exceeded by one person' with your name next to it.",
            "checks": {"social": 1, "money": 1},
            "effects": {"social": "+M", "money": "-M"},
        },
        {
            "label": "Make something yourself",
            "description": "Handmade is thoughtful.",
            "critical_success": "Your little felt reindeer is so charming that Brenda puts it on her monitor, and it stays there.",
            "success": "Brenda looks at it for a long moment and says it is 'very you'. You take it well.",
            "mild_success": "It is a bit lumpy, but it is obviously made with love and glue.",
            "mild_failure": "The glue has not dried and it sticks to the wrapping paper.",
            "failure": "The reindeer has one antler, and Brenda asks whether it is an injury.",
            "critical_failure": "The reindeer falls apart in the box and Brenda opens a small bag of felt dust.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_biscuit_rota",
                                "option": "bake_your_own",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You bake, as you did for the rota. Brenda eats one, closes her eyes and says nothing for a full minute.",
                    "mild_success": "Brenda says she had your biscuits last time. She takes the tin anyway.",
                    "failure": "The biscuits have set hard. Brenda uses one to hold her door open.",
                }
            ],
        },
        {
            "label": "Swap names with someone",
            "description": "Trade Brenda for an easier person.",
            "critical_success": "You swap for a man who loves anything with a sausage on it, and everyone leaves happy.",
            "success": "The swap works. Your new person likes cats, and you know what to do.",
            "mild_success": "You swap, but the new person is on holiday until January.",
            "mild_failure": "You swap, and your new person is Brenda's sworn enemy. It gets complicated.",
            "failure": "The swap is overheard and the office is quietly cross with you.",
            "critical_failure": "Everybody swaps, nobody remembers who has whom, and the whole thing is cancelled after lots and lots of emails.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
    ],
}
