# The Night Shift

EVENT = {
    "id": "vamp_night_shift",
    "forms": ["vampire"],
    "conditions": {"flags": ["-has_job"]},
    "weight": 1.5,
    "title": "The Night Shift",
    "description": (
        "Being immortal is expensive. Capes don't clean themselves. You "
        "need a job, and it has to be at night.\n\n"
        "The job centre has three options for someone with 'unusual "
        "hours and excellent night vision'."
    ),
    "options": [
        {
            "label": "Work at the blood bank",
            "description": "Tempting. Very tempting.",
            "critical_success": "You're running the whole blood bank within a week. Donations double, because people find your stare oddly persuasive.",
            "success": "You're the most dedicated employee they've ever had. You know every blood type by smell. Promotion within a month.",
            "mild_success": "You get the job and keep your fangs to yourself, mostly. Your manager has started counting the bags at the end of every shift.",
            "mild_failure": "One bag goes missing on your first night. Nobody can prove anything, but you're moved to the biscuit table on worse pay.",
            "failure": "The stock goes down mysteriously every night. You are moved to the gift shop.",
            "critical_failure": "You're found asleep in the fridge, surrounded by empty bags and wearing a straw like a necklace. You're moved to the gift shop, where they watch you.",
            "checks": {"stress": -1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "sets": {"flags": ["has_job"], "income": 14},
            "failure_sets": {"flags": ["has_job"], "income": 6},
        },
        {
            "label": "Late-night radio host",
            "description": "A spooky voice for a spooky hour.",
            "critical_success": "'Midnight with the Count' is heard all over the country. You get a fan club, a jingle and a sponsor who sells blackout curtains.",
            "success": "'Midnight with the Count' becomes a hit. People who can't sleep, all over the country, love you.",
            "mild_success": "You get the slot, but it's 4am on a radio channel mostly used by taxi drivers. They love you, though. All seven of them.",
            "mild_failure": "The show airs, but you keep forgetting to breathe between sentences and worried listeners ring in. You're moved to the weather.",
            "failure": "Your only caller is a vampire hunter, every night. He's quite nice, actually. He's also writing down your address.",
            "critical_failure": "You read your own address out during a competition. The prize is 'meet the host'. Three people with crossbows enter. The show survives. Your nerves don't.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "vamp_hunters_door"}]},
                    "success": "Your show is a hit. The Vampire Hunters' Guild phone in every week to request songs and pretend they aren't them.",
                },
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Your degree turns out to be no use at all, which is perfect for 3am radio. 'Midnight with the Count' is a hit.",
                    "critical_success": "You talk about your university essay, a Count rings in to correct the dates from memory, and people who can't sleep all over the country take notes.",
                    "failure": "You talk about your university essay. Your only caller is a vampire hunter, every night. He's quite nice, actually.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "+S"},
            "sets": {"flags": ["has_job"], "income": 10},
            "failure_sets": {"flags": ["has_job"], "income": 8},
        },
        {
            "label": "Night security guard",
            "description": "Quiet. Dark. Perfect.",
            "critical_success": "You catch a gang of art thieves just by standing behind them in the dark. The museum gives you a medal and a key to the Egyptian rooms.",
            "success": "You catch three burglars in your first week just by appearing behind them. They go straight to the police and confess everything.",
            "mild_success": "You get the job, but the motion-sensor lights don't notice you, so you work in total darkness. Fine by you, very confusing for the cameras.",
            "mild_failure": "The night is quiet, apart from the CCTV operator, who quits after noticing you have no reflection in the glass cases.",
            "failure": "The museum's mummy keeps trying to make friends. It's exhausting.",
            "critical_failure": "Burglars break in, see you and scream, so you scream back. Everyone runs. You're found three hours later hiding inside an Egyptian stone coffin.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "money": "+S"},
            "sets": {"flags": ["has_job"], "income": 8},
            "failure_sets": {"flags": ["has_job"], "income": 8},
        },
        {
            "label": "Live off the Count's old savings",
            "key": "live_off_your_centuries_of_savings",
            "description": "He said to help yourself. He was very good with money in 1720.",
            "critical_success": "You find accounts in four banks, a chest of gold coins and a share in a shipping company that someone is very keen to buy back.",
            "success": "You find his old bank account, with three hundred years of interest. You needn't work for quite a while.",
            "mild_success": "The account still exists, but the bank has charged three centuries of admin fees. There's a little left, enough for a new cape.",
            "mild_failure": "You find the account but not the password, which the Count set in 1720. The security question is 'favourite plague'.",
            "failure": "The bank account was in a currency that hasn't existed for 200 years. You get £3 and a commemorative mug.",
            "critical_failure": "The bank does have records from 1720, and takes every penny you have to pay what the Count still owes. You leave very quickly through a window.",
            "critical_failure_effects": {"money": "=0"},
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"failure": 3},
        },
    ],
}
