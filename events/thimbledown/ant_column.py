# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thimbledown_queens_tenth [thimbledown/queens_tenth.py]: talk_to_the_ant_queen on high success (in 3 to 7 days)
# --- End of story links ---

# Thimbledown: the ants want the winter stores.

EVENT = {
    "id": "thimbledown_ant_column",
    "title": "The Ants Come Marching",
    "forms": ["miniature"],
    "place": "thimbledown",
    "description": "A column of ants stretches back to the patio, all heading for the village's winter store of crumbs. The mayor, who wears a bottle top as a hat, asks for your ideas.",
    "options": [
        {
            "label": "Hold the line",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thimbledown_wasp_raid",
                                "option": "charge_with_a_darning_needle",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The ants have heard what you did to the wasps. They turn round in an orderly way.",
                },
            ],
            "description": "Stand in the gateway with a lolly stick.",
            "critical_success": "Not one ant gets past you. They salute and march off. The songs about it are already being written.",
            "success": "You bat them back until they give up. The stores are safe.",
            "mild_success": "You save most of the crumbs and only get bitten a bit.",
            "mild_failure": "They march round you.",
            "failure": "They march over you, biting as they go.",
            "critical_failure": "They carry you off with the crumbs and it takes all night to escape.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Lay a false sugar trail",
            "description": "Send them round the other way.",
            "critical_success": "The whole column veers off and never returns. The mayor gives you a fistful of buttons.",
            "success": "The ants follow your trail away from the village, and the mayor pays up.",
            "mild_success": "Most of them fall for it. You earn a button.",
            "mild_failure": "The trail runs out too soon.",
            "failure": "Your trail leads them straight to your own bed.",
            "critical_failure": "You spill the sugar all over the village square.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Talk to the ant queen",
            "description": "Everyone has a price.",
            "critical_success": "You and the queen agree a treaty over tea. The ants now deliver crumbs instead of stealing them.",
            "success": "She accepts a tenth of the crumbs and leaves the rest.",
            "mild_success": "An uneasy peace until spring.",
            "mild_failure": "She is too busy to see you.",
            "failure": "You call her 'your antship' and she is offended.",
            "critical_failure": "She declares war on you personally.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thimbledown_queens_tenth",
                                "option": "offer_her_a_tour_instead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "She remembers the tour fondly. She accepts a tenth of the crumbs and leaves "
                    "the rest.",
                    "failure": "You offer another look at the sights. She has seen them, and is offended.",
                }
            ],
        },
    ],
}
