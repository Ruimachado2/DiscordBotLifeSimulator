# The first day of every life: who tells it (engine/storyteller.py).

EVENT = {
    "id": "choose_storyteller",
    "title": "Who Is Telling This?",
    "description": (
        "A new life needs somebody to tell it. Four volunteers are waiting "
        "in the hall. Whoever gets the job decides how much trouble turns "
        "up."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "An ordinary life",
            "description": "The Town Clerk reads it out, one thing at a time.",
            "critical_success": "The Clerk is delighted and stamps it twice, in purple.",
            "success": "The Clerk nods and files the life under Ordinary.",
            "mild_success": "The Clerk files it, more or less under Ordinary.",
            "mild_failure": "The Clerk loses the form, finds it, and files it anyway.",
            "failure": "The Clerk spills tea on the form, sighs and files the soggy copy.",
            "critical_failure": "The stamp breaks. The Clerk writes ORDINARY by hand and looks personally hurt.",
            "checks": {},
            "effects": {},
            "choice_sets": {"flags": ["teller_usual"]},
        },
        {
            "label": "A gentle life",
            "description": "Aunt Marjorie tells it, with a blanket and biscuits.",
            "critical_success": "Marjorie smiles widely and puts the good biscuits out.",
            "success": "Marjorie settles into the armchair and begins.",
            "mild_success": "Marjorie begins, after finding her glasses.",
            "mild_failure": "Marjorie begins at the wrong chapter, then goes back.",
            "failure": "Marjorie nods off on the first page, but gently.",
            "critical_failure": "Marjorie drops every page, laughs, and promises nothing bad is in them anyway.",
            "checks": {},
            "effects": {},
            "choice_sets": {"flags": ["teller_gentle"]},
        },
        {
            "label": "Utter chaos",
            "description": "A Man With a Kazoo tells it. Nobody asked him to.",
            "critical_success": "The man plays a fanfare so loud that a neighbour applauds.",
            "success": "The man accepts with a long, confident toot.",
            "mild_success": "The man accepts, somewhat off key.",
            "mild_failure": "The man toots uncertainly, then picks up speed.",
            "failure": "The man swallows part of the kazoo and carries on regardless.",
            "critical_failure": "The man produces a second kazoo. This was always going to happen.",
            "checks": {},
            "effects": {},
            "choice_sets": {"flags": ["teller_chaos"]},
        },
        {
            "label": "A slow burn",
            "description": "The Lighthouse Keeper tells it. Quiet at first.",
            "critical_success": "The Keeper lights the lamp and it shines beautifully.",
            "success": "The Keeper lights the lamp and starts, very calmly.",
            "mild_success": "The Keeper starts, after a long look at the sea.",
            "mild_failure": "The Keeper takes three goes to light the lamp.",
            "failure": "The lamp goes out twice. The Keeper says that's part of it.",
            "critical_failure": "A gull steals the first page. The Keeper says it wasn't needed yet.",
            "checks": {},
            "effects": {},
            "choice_sets": {"flags": ["teller_slow_burn"]},
        },
    ],
}
