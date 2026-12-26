# The Great Stationery Stampede

EVENT = {
    "id": "season_school_stationery_rush",
    "season": "back_to_school",
    "weight": 2,
    "title": "The Great Stationery Stampede",
    "description": (
        "It's September, and the back-to-school aisle has opened. Whether "
        "you're heading back to a classroom, a desk or an evening class, "
        "the smell of fresh notebooks is calling you.\n\n"
        "Unfortunately, it is calling everyone else too. A crowd has "
        "gathered at the last shelf of glitter gel pens. Someone is "
        "stretching."
    ),
    "options": [
        {
            "label": "Charge for the gel pens",
            "description": "There are twelve colours and you need all of them.",
            "critical_success": "You slide under a trolley, roll past a pensioner and rise holding the last full pack of glitter gel pens. The crowd applauds. A child asks for your autograph.",
            "success": "You weave through the stampede like a stationery ninja and grab a pack of gel pens. Every colour. Even the gold one.",
            "mild_success": "You get the gel pens, but only after a tug of war that leaves you with the pack and someone else with the lid. Your gold pen is already drying out.",
            "mild_failure": "You reach the shelf just as the last pack goes. You leave with a single beige highlighter and a bruised ego.",
            "failure": "You trip over a display of compasses and spend the stampede pinned under a pile of protractors. The gel pens are gone. So is your dignity.",
            "critical_failure": "You charge so hard you crash into the glue stick tower. It topples. You are stuck to the floor, a pencil case and a stranger until the shop closes.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
        {
            "label": "Buy a planner and become a new person",
            "description": "This year you'll be organised. This year is different.",
            "critical_success": "You buy the perfect planner and actually fill it in. Every day. Colour-coded. For the first time in your life you know what Thursday holds.",
            "success": "Your new planner is beautiful and you use it every morning. You feel calm, smug and very slightly in control.",
            "mild_success": "You fill in the planner for a whole week before forgetting it exists. That week was the most organised week of your life.",
            "mild_failure": "You spend so long decorating the cover of the planner that you never write anything inside it. It's very pretty, though.",
            "failure": "You lose the planner on the bus home. Somewhere, a stranger now knows all your plans for the year.",
            "critical_failure": "You write every plan in the planner, then realise it's last year's. You have been carefully organising a year that already happened.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-M", "intelligence": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You haven't felt this organised since finals. You fill in the whole term and feel very grown up.",
                    "failure": "You lose it on the bus, exactly as you lost your dissertation notes. Some things a degree can't fix.",
                }
            ],
        },
        {
            "label": "Reuse last year's chewed pen",
            "description": "It still works. Mostly. It has character.",
            "critical_success": "Your trusty old pen turns out to be a rare vintage model. A collector offers you a fortune, but you keep it. You feel unstoppable and slightly mysterious.",
            "success": "You skip the stampede entirely and stroll past with your battered pen. It writes perfectly. You feel wise and untroubled.",
            "mild_success": "The pen works fine, although it leaks a little blue spot onto every page. You decide it's your signature.",
            "mild_failure": "The pen gives out halfway through your first sentence of the year. You finish it in eyeliner borrowed from a stranger.",
            "failure": "The chewed pen explodes in your pocket. You spend the first week of September with one blue leg.",
            "critical_failure": "The old pen leaks, then snaps, then somehow the ink gets in your hair. Everyone calls you 'the Smurf' until October.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Rescue the office stapler",
            "description": "Someone 'borrowed' it before summer. It's time.",
            "critical_success": "You stage a daring raid on the finance department and recover not only the stapler but the missing hole punch. Your colleagues carry you around the office on their shoulders.",
            "success": "You find your beloved stapler on a desk in another department and calmly take it back. Your workspace feels whole again.",
            "mild_success": "You get the stapler back, but it's been loaded with pink staples. You accept this new chapter.",
            "mild_failure": "You find the stapler, but its new owner has labelled it with their name. A tense negotiation ends in a time-share agreement.",
            "failure": "You take the stapler back, only to learn it was never yours. Yours is in your drawer. An awkward meeting follows.",
            "critical_failure": "Your stapler raid sets off the fire alarm. The whole building is evacuated into the drizzle. You are still holding the stapler.",
            "conditions": {"flags": ["has_job"], "age": {"min": 18}},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
