# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   season_spring_doll_returns [seasonal/spring_doll_returns.py]: any option (in 4 to 10 days)
# --- End of story links ---

# The Spring Clean

EVENT = {
    "id": "season_spring_cursed_cleaning",
    "season": "spring",
    "weight": 2,
    "title": "The Spring Clean",
    "description": (
        "The sun is out, the daffodils are up and you've been seized by "
        "the urge to spring clean. Deep in the back of a cupboard, behind "
        "a box of mystery cables, you find a small wooden doll.\n\n"
        "You have never seen it before. It is warm. It is smiling. It was "
        "not smiling a second ago."
    ),
    "options": [
        {
            "label": "Keep cleaning and ignore it",
            "description": "It's just a doll. The skirting boards won't dust themselves.",
            "critical_success": "You clean the whole house top to bottom and it sparkles like a showroom. The doll seems impressed. It's now dusting too. You decide not to ask.",
            "success": "The spring clean is a triumph: clear surfaces, fresh air, a house that smells of lemons. The doll sits quietly on a shelf, behaving.",
            "mild_success": "You get the kitchen done before the doll starts turning up in every room you've just cleaned. Half a clean house, one very mobile doll.",
            "mild_failure": "Every time you turn around, the hoover has been unplugged. The doll has a tiny, guilty bit of fluff on it.",
            "failure": "You spend all day cleaning and somehow the house is dirtier. There are tiny footprints in the dust. They lead to the doll.",
            "critical_failure": "You finish the clean, go to bed, and wake up to find every cupboard emptied onto the floor and the doll sitting on top of the pile, wearing your sock as a hat.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell it online",
            "description": "'Vintage doll, haunted (?), collection only.'",
            "critical_success": "A collector of haunted objects pays a fortune for it and thanks you with tears in their eyes. The doll waves goodbye. Your bank account waves hello.",
            "success": "It sells within an hour to someone who asks no questions. You make a tidy profit and the house feels lighter.",
            "mild_success": "It sells for a modest sum, but the buyer leaves a review: 'doll arrived before I ordered it'.",
            "mild_failure": "The buyer returns it, then returns it again, though you never sent it back the second time.",
            "failure": "Three buyers, three refunds, three messages that just say 'no'. The doll is back on your shelf, looking smug.",
            "critical_failure": "You post the listing. The listing's photo changes overnight. Now the doll is holding a tiny picture of you. Nobody buys it, and you can't delete the advert.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "critical_success_effects": {"money": "+XL"},
        },
        {
            "label": "Bury it in the garden",
            "description": "Deep. Under the rhubarb.",
            "critical_success": "You bury the doll and, overnight, your garden explodes into bloom. The rhubarb is two metres tall. You win Best Garden at the spring fair, and the doll gets a mention in your speech.",
            "success": "The doll goes under the rhubarb and is still there in the morning. The house feels peaceful, and the rhubarb looks unusually healthy.",
            "mild_success": "The doll stays buried, mostly, though you keep finding small holes in the lawn in the morning.",
            "mild_failure": "The next morning, the doll is back on your pillow. It has soil on its face. You do not sleep well.",
            "failure": "You dig the hole, put in the doll, turn to get the spade and the hole is empty. So is the spade.",
            "critical_failure": "The doll comes back every day, a little closer to your bed and a little more covered in rhubarb. You start leaving it biscuits. It's a relationship now.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_rhubarb",
                                "option": "move_the_boundary_string",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The doll goes in among the rhubarb you so cunningly won, and is still there in the morning.",
                }
            ],
        },
        {
            "label": "Adopt it as a house guest",
            "conduct": "kind",
            "description": "Name it. Give it a little chair. Be nice.",
            "critical_success": "You name the doll Margot and give it a chair by the window. From then on, things in the house quietly fix themselves. You've never had a better housemate.",
            "success": "The doll seems happy with its little chair. Lost keys keep turning up in its lap, which is helpful, if eerie.",
            "mild_success": "The doll accepts your hospitality but insists, somehow, on watching every TV programme with you.",
            "mild_failure": "The doll prefers a different chair. Yours. You find it there every morning, warm.",
            "failure": "Your friends refuse to visit while 'that thing' is in the house. The doll looks hurt. So do you.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "The doll invites its friends. You now have eleven small wooden house guests, and they hold meetings at night.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
