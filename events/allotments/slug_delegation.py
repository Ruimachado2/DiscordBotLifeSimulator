# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_slug_treaty [allotments/slug_treaty.py]: negotiate_a_treaty on a win (in 3 to 8 days)
# --- End of story links ---

# The Slug Delegation

EVENT = {
    "id": "allot_slug_delegation",
    "title": "The Slug Delegation",
    "description": (
        "You are looking after an allotment plot for someone on holiday, and the slugs are attacking the lettuces. They are standing in a neat line, and the one at the front seems to be waiting to talk about a deal."
    ),
    "options": [
        {
            "label": "Negotiate a treaty",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_slug_treaty",
                                "option": "march_out_beside_them",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The slugs remember you as a friend from the snail war. They agree before you finish your sentence.",
                    "failure": "You offend the lead slug by forgetting its war stories. The lettuces are gone by nightfall.",
                },
            ],
            "description": "One lettuce for them, the rest for you.",
            "critical_success": "The slugs accept, keep every promise and guard the plot against snails.",
            "success": "A deal is struck. They take the end lettuce and leave the rest.",
            "mild_success": "They agree, but their idea of one lettuce is generous.",
            "mild_failure": "Talks drag on all afternoon. They eat during the breaks.",
            "failure": "You offend the lead slug. The lettuces are gone by nightfall.",
            "critical_failure": "You somehow give away all green vegetables for ever. It is written in slime and looks official.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Patrol by torchlight",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "allot_slug_treaty", "option": "say_you_were_never_at_war"}
                        ]
                    },
                    "mild_success": "You get most of them. One remembers your clever rule and hides in your boot.",
                    "failure": "The slugs remember your clever rule. You catch a chill and they catch a lettuce.",
                },
            ],
            "description": "Pick them off one at a time and rehome them far away.",
            "critical_success": "You clear the plot and escort the slugs to a lovely ditch. Not a leaf is lost.",
            "success": "Sixty slugs are relocated. The lettuces survive the night.",
            "mild_success": "You get most of them. The clever ones hid in your boot.",
            "mild_failure": "Your torch dies and you tread very carefully for two hours.",
            "failure": "You catch a chill and the slugs catch a lettuce.",
            "critical_failure": "They were home before you. They have somehow got into your sandwiches.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Outwit them with science",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_diagram_gallery",
                                "option": "draw_a_sequel",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your diagrams have been in a gallery. The slugs study this one for a long while, and go elsewhere.",
                    "failure": "The slugs don't like your recent art. They make a bridge over the copper to show it.",
                },
            ],
            "description": "Copper tape, grit and a diagram.",
            "conditions": {"intelligence": {"min": 55}},
            "critical_success": "Your defences are so good that the allotment newsletter prints the diagram.",
            "success": "The slugs reach the copper, think about it and go elsewhere.",
            "mild_success": "It holds on three sides. You forgot the fourth.",
            "mild_failure": "You build a flawless ring of copper with the biggest slug inside it.",
            "failure": "The slugs form a bridge. You watch it happen with real respect.",
            "critical_failure": "The slugs take the copper tape. You never see it again, but you hear rumours of a fort.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
        },
        {
            "label": "Call on the frogs",
            "description": "They owe you one, from Plot Nine.",
            "conditions": {
                "happened": [
                    {"event": "allot_frog_pond", "option": "join_the_frogs", "outcome": "win"}
                ]
            },
            "critical_success": "A damp army arrives and the slugs leave in perfect order, never to return.",
            "success": "Two frogs sit by the lettuces. That settles it.",
            "mild_success": "One frog turns up and does its best.",
            "mild_failure": "The frogs hold a meeting about it first.",
            "failure": "The frogs take the slugs' side.",
            "critical_failure": "Two hundred frogs arrive and flatten the lettuces.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
        },
        {
            "label": "Offer them the compost terms",
            "description": "It worked on your doorstep.",
            "conditions": {
                "happened": [
                    {"event": "camp_slug_deputation", "option": "hear_them_out", "outcome": "win"}
                ]
            },
            "critical_success": "The slugs have already heard that you are fair. They move to the compost heap and post a guard on the lettuces.",
            "success": "These slugs have heard of the arrangement. They file off to the compost heap, content.",
            "mild_success": "They accept, apart from one who wants to see the doorstep.",
            "mild_failure": "They are a different branch and want their own talks. Long ones.",
            "failure": "They say the other slugs got a very bad deal, and eat a lettuce to make the point.",
            "critical_failure": "You mention your doorstep. They ask for the address.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
