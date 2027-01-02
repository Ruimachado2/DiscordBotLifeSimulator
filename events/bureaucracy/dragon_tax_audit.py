# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_dragon_tax_reaudit [bureaucracy/dragon_tax_reaudit.py]: hire_an_accountant on extreme failure (in 7 days)
# --- End of story links ---

# The Tax Dragon

EVENT = {
    "id": "admin_dragon_tax_audit",
    "title": "The Tax Dragon",
    "description": (
        "You're being audited. The tax office has sent their most senior "
        "inspector, Mr Smouldersby, who is a dragon. He's sitting on your "
        "shoebox of receipts as though it were a hoard.\n\n"
        "'Every penny,' he rumbles, smoke curling from his nostrils, "
        "'will be accounted for.' Your living room is getting very warm."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Go through every receipt with him",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_dragon_tax_return"}]},
                    "success": "Every receipt checks out. He mentions his colleague in the reading glasses left a note about you: 'keeps receipts'. He flies off, slightly disappointed.",
                    "mild_success": "His colleague in the reading glasses has left notes on your kitchen and your filing. You scrape through.",
                    "failure": "He has his colleague's notes from last time. He sets fire to the receipts she didn't like either. You owe more than you earned.",
                }
            ],
            "description": "Slowly. Carefully. Avoid the fire.",
            "critical_success": "You find he owes you a rebate. A big one. Mr Smouldersby pays it in gold coins from his own hoard, grumbling.",
            "success": "Every receipt checks out. The dragon nods, slightly disappointed, and flies off.",
            "mild_success": "Most receipts check out. He keeps the one for the novelty mug as 'a fine'.",
            "mild_failure": "He finds you claimed a cat as a business expense. He's not angry, just smoking a bit.",
            "failure": "He sets fire to the receipts he doesn't like. That's most of them. You owe more than you earned.",
            "critical_failure": "He sets fire to the receipts, the shoebox, the sofa and your eyebrows, then adds a fine for the smoke.",
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "critical_success_effects": {"money": 1200},
        },
        {
            "label": "Challenge him to single combat",
            "description": "Your ancestors would want you to.",
            "critical_success": "You defeat the tax dragon with a fire extinguisher and a rolled-up newspaper. All your taxes are written off as 'spoils of war'.",
            "success": "You drive him out of the house with the garden hose. He leaves a note saying 'audit postponed'.",
            "mild_success": "You hold him off long enough for him to get bored. He'll be back next year.",
            "mild_failure": "He sneezes on you. Your hair is singed and you smell of barbecue for a week.",
            "failure": "He breathes fire. You're badly burnt and fined for 'attacking a tax officer'.",
            "critical_failure": "He breathes fire properly, for the first time in years. He's quite proud of it. The council, who hear about the fire, are rather less so.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+L", "money": "+M"},
            "failure_effects": {"health": -30},
            "failure_sets": {"rep": {"council": "-2"}},
            "deadly": "Had their money checked by a dragon and came out crispy",
            "critical_failure_sets": {"rep": {"council": "-3"}},
        },
        {
            "label": "Offer him a shiny thing",
            "description": "Dragons love shiny things. Everyone knows that.",
            "critical_success": "You give him a tin of buttons. He's overcome with emotion, closes your audit and sends you a Christmas card every year.",
            "success": "He takes the silver teapot and agrees your accounts are 'in order'. Nobody needs to know.",
            "mild_success": "He takes the teapot and only audits half your accounts.",
            "mild_failure": "He takes the teapot, then audits you anyway.",
            "failure": "Bribing a tax inspector is a crime. He adds the teapot to the evidence and the fine to your bill.",
            "critical_failure": "He wants more shiny things. He helps himself to the least valuable thing you own, just to get started, if you own anything worth taking.",
            "checks": {"social": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"money": "-M"},
            "critical_failure_sets": {"flags": ["-item_any"]},
        },
        {
            "label": "Hire an accountant",
            "description": "A brave one.",
            "critical_success": "Your accountant turns out to be a knight, retired. She settles the audit with one look and a stern word.",
            "success": "The accountant sorts everything in an afternoon, wearing an oven glove.",
            "mild_success": "The accountant sorts most of it, then flees, leaving her calculator.",
            "mild_failure": "The accountant faints at the sight of the dragon. You have to pay her anyway.",
            "failure": "The accountant and the dragon get on so well they go into business together. Against you.",
            "critical_failure": "The dragon eats the accountant's briefcase with your accounts in it. You're audited again next week.",
            "conditions": {"money": {"min": 20}},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "money": "-M"},
        },
        {
            "label": "Show him your councillor's lanyard",
            "description": "A public servant, like himself.",
            "conditions": {"flags": ["elected_councillor"]},
            "critical_success": "He is so moved to meet a colleague that he finds you a rebate, and you both complain about meetings until dark.",
            "success": "He checks the lanyard, clears his throat and finds your accounts 'broadly in order'.",
            "mild_success": "He only audits the odd-numbered receipts.",
            "mild_failure": "He says councillors get the thorough version.",
            "failure": "He reports you to the standards committee, and fines you while you wait.",
            "critical_failure": "He asks how a goat's rival can pay for a teapot like this. The fine is enormous.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
