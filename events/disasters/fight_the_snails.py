# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   disaster_snail_treaty [disasters/snail_treaty.py]: negotiate_with_the_snail_king on a big win (in 8 to 20 days)
# --- End of story links ---

# Dealing with a spreading snail infestation (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_snails",
    "title": "There Are More Snails",
    "description": (
        "The snails have organised. They've formed a line on the kitchen counter that "
        "spells something. You think it's 'OURS'. A big snail sits on the kettle like a "
        "small slimy king.\n\n"
        "Every night you leave them, there'll be more."
    ),
    "conditions": {"flags": ["disaster_snails"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Hire a pest controller",
            "description": "A serious man with a van that says SNAIL SOLUTIONS.",
            "critical_success": "He gets every last snail, rehomes them in a nature reserve, and gives you a discount for the story. They're gone.",
            "success": "He sucks them all up with a special hoover and takes them to the countryside. They're gone.",
            "mild_success": "He gets most of them. The few left behind leave in shame. They're gone.",
            "mild_failure": "He takes the money and one snail. The rest stay, and multiply.",
            "failure": "He's allergic to snails. He leaves in an ambulance. The snails spread.",
            "critical_failure": "He joins the snails. You don't know how. They spread.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_snails"]},
            "failure_sets": {"flags": ["spread_snails"]},
        },
        {
            "label": "Negotiate with the snail king",
            "description": "Kneel by the kettle. Speak slowly.",
            "critical_success": "The snail king listens, considers, and leads his people out of the house in a slow, dignified procession. It takes all night. They're gone.",
            "success": "You offer the garden in return for the house. The snail king agrees. They're gone.",
            "mild_success": "You agree on the shed. They move out, slowly. They're gone, mostly.",
            "mild_failure": "The snail king wants the bedroom too. Talks break down. More snails.",
            "failure": "The snail king ignores you. His people spread to the bathroom.",
            "critical_failure": "You accidentally declare war on the snails. They're everywhere.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"flags": ["-disaster_snails"]},
            "failure_sets": {"flags": ["spread_snails"]},
        },
        {
            "label": "Salt the doorways",
            "description": "The old ways are the best ways.",
            "critical_success": "A perfect ring of salt round the house. The snails take one look and leave for good.",
            "success": "The salt line works. The snails retreat to the garden. They're gone.",
            "mild_success": "It works, though the house now crunches when you walk. They're gone.",
            "mild_failure": "You run out of salt halfway round. The snails find the gap.",
            "failure": "It rains. The salt washes away. The snails are delighted.",
            "critical_failure": "You salt the wrong side of the door. You're now locked in with them.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "sets": {"flags": ["-disaster_snails"]},
            "failure_sets": {"flags": ["spread_snails"]},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Live with them",
            "text_variants": [
                {
                    "conditions": {"flags": ["hedgehog_friends"]},
                    "success": "The hedgehogs who work nights talk to them quietly. By morning the snails have simply left.",
                    "failure": "The hedgehogs say snails in the house are not their job. More keep coming.",
                }
            ],
            "description": "They're quiet. Mostly.",
            "critical_success": "The snails turn out to be excellent housemates. They clean the windows by crawling on them. You learn to like them, and they slowly move on.",
            "success": "You learn to share. One morning, they've simply left. Snails are like that.",
            "mild_success": "You stop noticing them. Then they're gone.",
            "mild_failure": "They do not leave. There are more of them. They're in your cereal.",
            "failure": "They're in your shoes, your bed and your bath. And more keep coming.",
            "critical_failure": "You wake with a snail on your face, and several hundred more watching.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"flags": ["-disaster_snails"]},
            "failure_sets": {"flags": ["spread_snails"]},
        },
        {
            "label": "Set the goose lodger on them",
            "description": "He'll eat anything that's yours.",
            "critical_failure": "He eats your shoes, with the snails in, and invites forty friends for seconds.",
            "failure": "He looks at the snails, looks at you and orders a takeaway. They spread.",
            "mild_failure": "He eats three and needs a lie down on your bed.",
            "mild_success": "He works through them slowly over a long night. They're gone, and so is the salad drawer.",
            "success": "Not one snail left. He expects thanks and your supper.",
            "critical_success": "He enjoys it so much that he leaves to open a snail restaurant. No snails, and no lodger.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "goose_lodger",
                ],
            },
            "sets": {
                "flags": [
                    "-disaster_snails",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_snails",
                ],
            },
            "critical_success_sets": {
                "flags": [
                    "-goose_lodger",
                ],
            },
        },
    ],
}
