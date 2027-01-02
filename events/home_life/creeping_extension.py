# The Creeping Extension

EVENT = {
    "id": "home_creeping_extension",
    "faction": "neighbours",
    "stages": ["adult", "senior"],
    "conditions": {"living": "own_place"},
    "title": "The Creeping Extension",
    "description": (
        "The neighbour's new extension is getting bigger. Not when the "
        "builders are working. At night. On its own.\n\n"
        "Last week it was at the fence. Now it's two feet into your garden "
        "and has eaten a rose bush. This morning, there's a small "
        "conservatory budding off it towards your kitchen window."
    ),
    "options": [
        {
            "label": "Complain to the council",
            "description": "Forms. Phone calls. A long wait on hold.",
            "critical_success": "The council sends an inspector who orders the extension to shrink back. It does, sheepishly, and leaves you a patio as an apology.",
            "success": "The council orders the extension to stop. It stops, sulking at the fence.",
            "mild_success": "The council says the extension can stay, but must stop growing. It agrees, but keeps peeking over the fence.",
            "mild_failure": "The council says they need a form for a self-growing extension. There isn't one. They'll make one. It'll take a year.",
            "failure": "The council sides with the extension. It turns out it's a protected building. It's grown a blue plaque.",
            "critical_failure": "The inspector goes into the extension to look around and is never seen again. The council blames you and sends you the bill for him.",
            "critical_failure_effects": {"stress": 35},
            "money_lost": {"critical_failure": -200},
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-2"}},
        },
        {
            "label": "Prune it back yourself",
            "description": "Hedge trimmers. Gloves. Courage.",
            "critical_success": "You prune it into a beautiful shape. The neighbour loves it, and the extension stays obediently on its own side.",
            "success": "You trim the extension back to the fence. It doesn't regrow. The neighbour doesn't notice.",
            "mild_success": "You trim it back, but it regrows a little every night. Pruning is your new hobby.",
            "mild_failure": "The extension shrugs off the trimmers and grows a little faster out of spite.",
            "failure": "The extension sprouts a window and stares at you every time you're in the garden.",
            "critical_failure": "The extension grows a door into your house and the neighbour walks in for breakfast.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Make friends with the extension",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "neighbour_basement_tunnel"}],
                        "not_happened": [
                            {
                                "event": "neighbour_basement_tunnel",
                                "option": "demand_they_fill_it_in",
                            }
                        ],
                    },
                    "mild_success": "It's friendly enough. It asks about the tunnel under your kitchen, as if they're related.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_basement_tunnel",
                            },
                        ],
                    },
                    "success": "You've got used to building work arriving uninvited. You and the extension are soon sharing a bench.",
                },
            ],
            "description": "It's lonely. It wants to grow towards someone.",
            "critical_success": "The extension adopts you. It grows you a lovely greenhouse and keeps your tomatoes warm all winter.",
            "success": "You and the extension come to an understanding. It grows a little bench for you to sit on.",
            "mild_success": "The extension is friendly but clingy. It's grown a little porch onto your back door.",
            "mild_failure": "The extension takes your friendliness as permission. It's in your shed now.",
            "failure": "The extension falls in love with your house. They're merging. You live in one big house now, with the neighbour.",
            "critical_failure": "The extension proposes to your house. Your house says yes. The wedding is a bricklaying ceremony.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Build an extension of your own",
            "description": "Fight bricks with bricks.",
            "critical_success": "Your extension is magnificent. The two extensions meet at the fence, shake hands and agree to stay put forever.",
            "success": "Your extension pushes the neighbour's back to the fence. You've gained a conservatory too.",
            "mild_success": "Your extension stops theirs at the fence. Your garden is mostly building now, but it's a nice building.",
            "mild_failure": "Your extension is small. Their extension laughs at it.",
            "failure": "The two extensions fight overnight. The garden is rubble. Both of you call your insurers.",
            "critical_failure": "The two extensions fuse into a giant building that stretches to the end of the street. The council gives it its own postcode.",
            "checks": {"money": 1},
            "difficulty": "hard",
            "effects": {"money": "-L", "happiness": "+L"},
            "failure_effects": {"stress": 20},
        },
    ],
}
