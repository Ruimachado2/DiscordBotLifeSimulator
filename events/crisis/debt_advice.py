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
            "description": "Wipe the slate clean. It costs your pride, not your money.",
            "critical_success": "The adviser spots that half the debt came from mis-sold insurance. The order wipes the rest, the refund leaves you in credit, and you walk out lighter than you've felt in years.",
            "success": "The order goes through. Every debt is written off, the letters stop, and you sleep through the night for the first time in months. The adviser warns you that you only get one.",
            "mild_success": "The order covers some of your debts but not the rest. Half the letters stop, which is half the dread.",
            "mild_failure": "You fill in the wrong box on page nine and the application comes back. The adviser says to try again next month, kindly.",
            "failure": "The application is refused on a technicality. You leave with a leaflet and the same drawer of letters.",
            "critical_failure": "The application is refused, and while you're out a bailiff leaves a note through your door. It's laminated, which feels personal.",
            "checks": {"intelligence": 1},
            "effects": {"money": "=0", "happiness": "-S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["-debt_relief_order"]},
            "sets": {"flags": ["debt_relief_order"]},
        },
        {
            "label": "Agree a repayment plan",
            "description": "Small payments, one phone call, no more letters.",
            "critical_success": "The adviser rings every lender herself. They freeze the interest, a hardship fund chips in, and the plan is so small you barely notice it.",
            "success": "The lenders agree to one small payment a month. A hardship grant helps, and the dread finally has an end date.",
            "mild_success": "Most of the lenders agree to the plan. One holds out, but the pile of letters is a lot smaller.",
            "mild_failure": "Half the lenders agree, and the other half add a late fee for the trouble of asking.",
            "failure": "The lenders won't budge, and spelling out every debt in one list makes it feel much bigger.",
            "critical_failure": "The lenders refuse, and one of them sells your debt to a company whose logo is a shark. They ring at dinner time.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+M", "stress": "-L"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "Move back in with your parents",
            "description": "No rent while you dig yourself out.",
            "critical_success": "Your parents clear the spare room, refuse to take a penny and make your favourite dinner. With no rent, the debt finally starts to shrink.",
            "success": "You move back home. No rent, home cooking and a lot less dread.",
            "mild_success": "You move back home. No rent, but your dad wants a weekly 'budget meeting' with a whiteboard.",
            "mild_failure": "You move back home and your old room is a craft studio now. No rent, at least, but you sleep under a loom.",
            "failure": "You move back home and it feels like failing. No rent, but you avoid your old friends for a while.",
            "critical_failure": "You move back home on the day of your little brother's engagement party. Every relative you have asks how the flat is going.",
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
            "mild_failure": "You put the letters back, but they're all you can think about at dinner.",
            "failure": "Pretending they aren't there only works until the next envelope lands on the mat. This one is from the bailiffs.",
            "critical_failure": "The drawer is so full it won't shut. A letter marked FINAL NOTICE flutters out at your feet, mid-sentence: 'court'.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["wanted_bailiffs"]},
        },
    ],
}
