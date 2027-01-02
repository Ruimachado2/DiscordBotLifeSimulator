# The Debt Advice Clinic: a way out of deep debt

EVENT = {
    "id": "debt_advice",
    "conditions": {"money": {"max": -60}},
    "weight": 6,
    "title": "The Debt Advice Clinic",
    "description": (
        "The red letters have their own drawer now. A leaflet on the "
        "library noticeboard catches your eye: free, no-judgement debt "
        "advice, Tuesdays, bring every letter you've been ignoring.\n\n"
        "You bring the whole drawer."
    ),
    "options": [
        {
            "label": "Apply for a debt relief order",
            "description": "Start again from zero. It costs your pride, not your money.",
            "critical_success": "The adviser sees that half the debt came from insurance you should never have been sold. The order removes the rest, you get money back, and you walk out happier than you've felt in years.",
            "success": "The order goes through. Every debt is written off, the letters stop, and you sleep through the night for the first time in months. The adviser warns you that you only get one.",
            "mild_success": "The order goes through on the third attempt, once they've found your middle name. The debts are gone, though nobody has told the letters, which keep coming for a month.",
            "mild_failure": "You fill in the wrong box on page nine and the application comes back. The adviser says to try again next month, kindly.",
            "failure": "The application is refused on a technicality. You leave with a leaflet and the same drawer of letters.",
            "critical_failure": "The application is refused, and while you're out a bailiff leaves a note through your door. It's laminated, which feels personal.",
            "checks": {"intelligence": 1},
            "effects": {"money": "=0", "happiness": "-S"},
            "failure_effects": {"stress": 15},
            "conditions": {"flags": ["-debt_relief_order"]},
            "sets": {"flags": ["debt_relief_order"]},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Agree a repayment plan",
            "description": "Small payments, one phone call, no more letters.",
            "critical_success": "The adviser rings every lender herself. They freeze the interest, a hardship fund chips in, and the plan is so small you barely notice it.",
            "success": "The lenders agree to one small payment a month. Some grant money helps, and at last you can see when it will all end.",
            "mild_success": "Most of the lenders agree to the plan. One holds out, but the pile of letters is a lot smaller.",
            "mild_failure": "Half the lenders agree, and the other half add a late fee for the trouble of asking.",
            "failure": "The lenders won't budge, and spelling out every debt in one list makes it feel much bigger.",
            "critical_failure": "The lenders refuse, and one of them sells your debt to a company whose logo is a shark. They ring at dinner time.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+M", "stress": "-L"},
            "sets": {"gloom": "-3"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_overdraft_goblin",
                                "option": "make_friends_with_him",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The overdraft goblin comes too, in a tie, and tells them you're 'a good person'. The lenders agree to one small payment a month.",
                    "mild_success": "The goblin argues your case over the lenders' biscuits. You get a plan, and he gets the biscuits.",
                    "failure": "The goblin means well, but eats the lenders' biscuits. They won't budge, and the list feels much bigger out loud.",
                },
                {
                    "conditions": {"happened": [{"event": "crisis_family_wants_it_back"}]},
                    "success": "Your mum's ledger turns out to be the best-kept record the adviser has ever seen. One small payment a month, and an end date.",
                    "failure": "The adviser adds the Family Ledger to the list. Seen in one column, it all feels much bigger.",
                },
            ],
        },
        {
            "label": "Move back in with your parents",
            "description": "No rent while you dig yourself out.",
            "critical_success": "Your parents clear the spare room, refuse to take a penny and make your favourite dinner. With no rent, the debt finally starts to shrink.",
            "success": "You move back home. No rent, home cooking and a lot less dread.",
            "mild_success": "You move back home. No rent, but your dad wants a weekly 'budget meeting' with a whiteboard.",
            "mild_failure": "You move back home and your old room is a craft studio now. No rent, at least, but you sleep under a loom.",
            "failure": "You move back home and it feels like failing. No rent, but you avoid your old friends for a while.",
            "critical_failure": "You move back home on the day of your cousin's engagement party. Every relative you have asks how the flat is going.",
            "conditions": {"living": ["shared", "own_place"], "age": {"max": 64}},
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
            "sets": {"living": "parents"},
            "failure_sets": {"living": "parents"},
        },
        {
            "label": "Put the letters back in the drawer",
            "description": "Not today. Maybe next Tuesday.",
            "critical_success": "On the way home you find a scratchcard in the gutter. It wins. Not enough to fix anything, but you laugh for the first time in weeks.",
            "success": "You spend the afternoon in the park instead. The debt is still there, but so is the sun.",
            "mild_success": "You go home and watch telly. You feel a little better, and a little guilty about feeling better.",
            "mild_failure": "You put the letters back, but they're all you can think about at dinner, especially the one from the bailiffs.",
            "failure": "Pretending they aren't there only works until the next envelope lands on the mat. This one is from the bailiffs.",
            "critical_failure": "The drawer is so full it won't shut. A letter marked FINAL NOTICE falls out at your feet, and you can see one word: 'court'.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["wanted_bailiffs"]},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "debt_advice", "option": "put_the_letters_back_in_the_drawer"}
                        ]
                    },
                    "success": "You've done this before. You put them back in order, newest on top, and go to the park. The sun is there too.",
                    "failure": "The adviser said this would happen. The next envelope has the bailiffs' crest on it.",
                }
            ],
        },
        {
            "label": "Ask the overdraft goblin to negotiate",
            "description": "He knows how they think. He is one of them.",
            "critical_failure": "He negotiates a fee for himself out of your next three months and eats the leaflet.",
            "failure": "He and the lender turn out to be cousins. They have a lovely catch-up. Nothing changes.",
            "mild_failure": "He gets them to lower it by about the price of a biscuit.",
            "mild_success": "He bangs his tiny fist and gets the late fees stopped.",
            "success": "He talks for two hours in nothing but small print. The lenders give up part of the debt and you can breathe.",
            "critical_success": "He finds a rule nobody has read since 1704. The lenders end up paying you for your trouble.",
            "conditions": {
                "happened": [
                    {
                        "event": "money_overdraft_goblin",
                        "option": "make_friends_with_him",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"gloom": "-2"},
        },
        {
            "label": "Ask about the staff hardship fund",
            "key": "member_ask_the_hardship_fund",
            "description": "It exists. Ms Hartigan keeps it in a tin.",
            "critical_success": "The fund hasn't been touched since 1981 and has been gathering interest. It clears a great deal.",
            "success": "Ms Hartigan opens the tin, counts it out and tells you not to mention it.",
            "mild_success": "There's a bit of money in the tin, and some lunch vouchers. It all helps.",
            "mild_failure": "The tin only has a note in it from the money team, saying they owe it money.",
            "failure": "You're not eligible until you've done forty years.",
            "critical_failure": "The application goes round the whole office for signing. Everyone knows, and nobody can look at you.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "gloom": "-2",
            },
        },
    ],
}
