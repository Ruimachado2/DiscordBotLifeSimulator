# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   crisis_family_wants_it_back [crisis/family_wants_it_back.py]: ask_family_for_help on a win (in 7 days)
# --- End of story links ---

# Eviction Notice

EVENT = {
    "id": "eviction",
    "conditions": {
        "money": {"max": 10},
        "living": ["shared", "own_place"],
        "flags": ["-home_owner"],
    },
    "weight": 5,
    "title": "Eviction Notice",
    "description": (
        "A letter is taped to your door. You're months behind on "
        "rent and the landlord has had enough: you have two weeks "
        "to pay up or get out."
    ),
    "options": [
        {
            "label": "Ask family for help",
            "description": "Swallow your pride and call home.",
            "critical_success": "Your family covers this month's rent and next month's, and the budgeting talk is surprisingly short and kind.",
            "success": "Your family covers the rent, with a long talk about budgeting. Somebody writes the sum on the back of an envelope, for later.",
            "mild_success": "Your family covers most of the rent, along with a spreadsheet, a lecture and a weekly phone call to check in. Somebody is keeping a tally.",
            "mild_failure": "Your family sends a little money and a lot of advice. It isn't quite enough, but nobody is shouting.",
            "failure": "They help a little, but it isn't enough and things get tense.",
            "critical_failure": "Your family sends a cheque, a lecture and a twelve-page budget plan. The cheque bounces. The lecture does not.",
            "conditions": {"social": {"min": 25}, "age": {"max": 64}},
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "-XS", "stress": "-M"},
            "followup": {"event": "crisis_family_wants_it_back", "in_days": 7},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "crisis_family_wants_it_back",
                            },
                        ],
                    },
                    "success": "Mum gets the ledger down before you've finished asking. She covers the rent and starts a fresh page, with a smiley sun.",
                    "mild_success": "They help a bit, after reading out last time's entries.",
                    "failure": "Your brother produces the chart. The answer is no, with references.",
                },
            ],
        },
        {
            "label": "Move in with a friend",
            "description": "A couch is better than the street.",
            "critical_success": "Your friend clears out the spare room, cuts you a key and says to stay as long as you like. Home, for now.",
            "success": "Your friend welcomes you in. It's cramped but you're safe.",
            "mild_success": "Your friend takes you in, though the sofa bed has a spring with a personal grudge against you.",
            "mild_failure": "You move in, but the flat is tiny and you keep arguing about the washing up.",
            "failure": "Living together strains the friendship.",
            "critical_failure": "You move in and flood the bathroom on the first night. You can stay, but now your friend only talks to you through notes on the fridge.",
            "conditions": {"social": {"min": 40}},
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S", "social": "+XS", "happiness": "-XS", "stress": "-S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"},
        },
        {
            "label": "Move back in with your parents",
            "description": "Your old room is still there. So are the rules.",
            "conditions": {"age": {"max": 64}},
            "critical_success": "Your parents have kept your room exactly as you left it, the fridge is full and nobody mentions the debt. No rent, and room to breathe.",
            "success": "You pack up and move back home. No rent while you get back on your feet, and a hot dinner every night.",
            "mild_success": "You move back home. No rent, but there's a curfew again and your mum has questions about your sleep schedule.",
            "mild_failure": "You move back home with your tail between your legs. No rent, but your old bedroom is now a home gym and you sleep next to a rowing machine.",
            "failure": "You move back home, and the whole street watches the van unload. No rent, at least, but your pride takes a beating.",
            "critical_failure": "You move back home to find your parents have taken in a lodger, who now has your room. You get the box room and a lot of awkward breakfasts.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "-XS"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
            "sets": {"living": "parents"},
            "failure_sets": {"living": "parents"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "home_kicked_out"}]},
                    "success": "The people who once asked you to pack a bag help you unpack it. No rent, and a hot dinner every night.",
                    "failure": "Your mum points out that the last time you lived here, the car ended up on a bus shelter. No rent, but you're watched.",
                },
                {
                    "conditions": {"happened": [{"event": "home_parents_patience"}]},
                    "success": "The mariachi band is on the step to welcome you home. No rent, and a hot dinner every night.",
                    "failure": "The mariachi band is on the step, playing something slow and pointed. No rent, at least.",
                },
            ],
        },
        {
            "label": "Take any job you can find",
            "description": "Double shifts, whatever pays.",
            "conditions": {"flags": ["-has_job"]},
            "critical_success": "You land steady work with extra shifts and a manager who pays early. You cover the rent with some to spare.",
            "success": "You find a job, take every shift going and scrape together the rent just in time.",
            "mild_success": "You get the job and just make the rent, with enough left over for one celebratory biscuit.",
            "mild_failure": "You get the job, but your first payday is a week too late. You're short, and very tired.",
            "failure": "You work yourself to exhaustion and still come up short.",
            "critical_failure": "You get the job and take so many shifts you nap in the stockroom, and you still come up short. The landlord sends a card saying 'nearly'.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"money": "+M", "health": "-S", "stress": "+L"},
            "sets": {"flags": ["has_job"], "income": 5},
            "failure_sets": {"flags": ["has_job"], "income": 5},
        },
        {
            "label": "Sell your belongings",
            "description": "Console, bike, anything of value.",
            "critical_success": "Your old console turns out to be a rare collector's item. You pay the rent and have enough left for a treat.",
            "success": "You raise enough to stay. The hot tub and the gaming PC go first, if you had them. It hurts, but it's just stuff.",
            "mild_success": "You raise just enough to stay, but you had to sell your bed. You're sleeping on the floor for a while.",
            "mild_failure": "You sell a few things for a fraction of what they're worth and still need more. The bike went for a fiver.",
            "failure": "You get far less than you hoped and lose things you loved.",
            "critical_failure": "You accidentally sell the fridge that came with the flat. Now you owe the rent and a fridge.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "-M"},
            "sets": {
                "personality": {"spender": "-1"},
                "flags": ["-item_hot_tub", "-item_gaming_pc"],
            },
        },
        {
            "label": "Ignore it and hope for the best",
            "description": "Maybe the landlord is bluffing.",
            "critical_success": "The landlord wins the lottery and moves abroad without a word. The new agent doesn't seem to know you exist.",
            "success": "The landlord, distracted by other problems, gives you more time.",
            "mild_success": "The landlord gives you another month, but now knocks every Monday to 'see how things are going'.",
            "mild_failure": "A sterner letter arrives, in red ink this time. You hide it under the first one. It has been copied to the bailiffs.",
            "failure": "You come home to find the locks changed and your things on the street. The bailiffs have your name now.",
            "critical_failure_effects": {"stress": 40, "happiness": -25},
            "critical_failure": "The landlord changes the locks while you're inside. You climb out of the window and ask a neighbour to pass you your shoes. The bailiffs are told before breakfast.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "-XS", "happiness": "+XS"},
            "failure_sets": {"flags": ["wanted_bailiffs"]},
        },
        {
            "label": "Offer the landlord the golden idol",
            "description": "Rent, in statue form.",
            "critical_failure": "The idol winks at him. He calls the police, a priest and a second landlord.",
            "failure": "He says he doesn't take idols, then takes it anyway and still wants the rent.",
            "mild_failure": "He accepts it for one month only.",
            "mild_success": "He weighs it, grunts and calls you square.",
            "success": "His eyes go enormous. The arrears are wiped and he fixes the window as a bonus.",
            "critical_success": "He retires on the spot, hands you the keys and asks only that you never give it back.",
            "conditions": {"flags": ["item_golden_idol"]},
            "checks": {"social": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "sets": {"flags": ["-item_golden_idol"]},
            "failure_sets": {"flags": ["-item_golden_idol"]},
        },
    ],
}
