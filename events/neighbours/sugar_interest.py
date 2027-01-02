# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_sugar_ledger [neighbours/sugar_ledger.py]: pretend_you_re_not_in on extreme failure or high failure or mild failure or mild success or high success (in 7 to 16 days)
# --- End of story links ---

# Mrs Pettifer comes back about the sugar she was hidden from.

EVENT = {
    "id": "neighbour_sugar_interest",
    "title": "Sugar With Interest",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "after": {
        "event": "neighbour_sugar_ledger",
        "option": "pretend_you_re_not_in",
        "outcome": ["loss", "mild_success", "success"],
        "in_days": [
            7,
            16,
        ],
    },
    "description": "Mrs Pettifer is back, and she has brought the notebook. 'You were behind the sofa,' she says. There is a new column headed 'HIDING', and the total is now measured in sacks.",
    "options": [
        {
            "label": "Settle up with a whole sack",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_marmalade",
                                "option": "make_marmalade",
                                "outcome": ["mild_success", "success"],
                            }
                        ]
                    },
                    "success": "She closes the book for good. You give her a jar of the marmalade from your greenhouse and she goes very quiet, then very nice.",
                    "mild_success": "She ticks the page. A jar of your home-made marmalade settles the last little extra.",
                },
            ],
            "description": "End it.",
            "critical_failure": "The sack splits on her doorstep. She charges you for every grain that got away.",
            "failure": "It's the fine sugar. You owe the ordinary kind. She adds a charge for changing it.",
            "mild_failure": "She weighs it twice and says you're four spoons short.",
            "mild_success": "She ticks the page. It's over, apart from one small extra note.",
            "success": "She closes the book for good and gives you a jar of her marmalade.",
            "critical_success": "She is so moved that she tears out the page and leaves you the notebook in her will.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Check her sums",
            "key": "audit_her_books",
            "description": "Numbers can be wrong.",
            "critical_failure": "Her sums are perfect and she finds an old borrowed egg while you watch.",
            "failure": "You lose your place at page sixty and have to agree to everything.",
            "mild_failure": "You find one error, in her favour. She's delighted.",
            "mild_success": "You knock off the interest for leap years. It helps a bit.",
            "success": "You prove the original cup was only three-quarters full. It's all over.",
            "critical_success": "It turns out she owes you: your family lent hers flour in 1961. She pays in cash.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Hide again",
            "description": "It nearly worked.",
            "critical_failure": "She has a key. Why does she have a key?",
            "failure": "You sneeze behind the sofa. She writes it down.",
            "mild_failure": "She waits on the step until you have to come out for the milk.",
            "mild_success": "She leaves a note and a stern drawing of a sofa.",
            "success": "She gives up at dusk. You've won this round.",
            "critical_success": "She thinks the silence means you've moved house, crosses you out and goes to bother number twelve.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
    ],
    "once": True,
}
