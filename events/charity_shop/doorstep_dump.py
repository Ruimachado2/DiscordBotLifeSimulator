# Left on the Step

EVENT = {
    "id": "thrift_doorstep_dump",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Left on the Step",
    "description": "You arrive to open the charity shop and find the doorway covered in bin bags, a rocking horse and half a canoe (a small boat). The sign says 'Please do not leave items here'.",
    "options": [
        {
            "label": "Drag it all in",
            "description": "Be strong and hopeful.",
            "critical_success": "Under the canoe is an antique clock. It sells for a fortune, the shop makes a record week and your finder's share is a very good one.",
            "success": "Everything is inside by ten, and the canoe sells by noon.",
            "mild_success": "You get most of it in. The rocking horse keeps the door from shutting.",
            "mild_failure": "A bag splits, and it's all nappies. Clean ones, but still.",
            "failure": "You hurt your back under half a canoe.",
            "critical_failure": "The pile falls on you and someone finds you hours later, putting a price on you.",
            "critical_success_effects": {"money": 350},
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Load it up and take it to the tip",
            "description": "Use the car.",
            "critical_success": "The man at the tip buys the rocking horse off you through the window for a very good sum.",
            "success": "Two trips and the doorway is clear. A hero's work.",
            "mild_success": "It all goes except the canoe, which won't fit at any angle.",
            "mild_failure": "Something leaks on your back seat that will never be identified.",
            "failure": "The canoe slides off the roof at the roundabout.",
            "critical_failure": "The rubbish dump won't let you in, the police stop you, and the rocking horse goes through the windscreen.",
            "effects": {"happiness": "+S"},
            "checks": {"intelligence": 1},
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Ring the council",
            "description": "This is what they're for.",
            "critical_success": "They arrive in minutes, apologise and give you a civic award with a small cheque.",
            "success": "A van comes before lunch. The council is never that fast.",
            "mild_success": "A man comes, looks at it, writes 'canoe' and leaves.",
            "mild_failure": "You're on hold until closing time.",
            "failure": "They fine the shop for the doorway, and you were the one who gave your name.",
            "critical_failure": "They declare the doorway unsafe and close it, with you still in it.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You ring as a councillor. A van arrives before you've put the phone down, with an apology.",
                    "failure": "'Councillor,' says the voice, 'you voted for that doorway fine yourself.'",
                }
            ],
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Ask the geese to carry it",
            "description": "They did like your receipt.",
            "conditions": {
                "happened": [
                    {
                        "event": "thrift_goose_donation",
                        "option": "write_them_a_proper_receipt",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Forty geese have it all inside in a minute, and leave a silver coin for the honour.",
            "success": "A line of geese moves everything upstairs. They want a receipt, of course.",
            "mild_success": "They bring in all but the canoe, which they've taken a liking to.",
            "mild_failure": "They bring it in, then bring more.",
            "failure": "They want three copies of the receipt and you have no way to make them.",
            "critical_failure": "They misunderstand, and by noon the whole shop is on the pavement.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"success": {"geese": "+1"}, "critical_success": {"geese": "+1"}},
        },
    ],
}
