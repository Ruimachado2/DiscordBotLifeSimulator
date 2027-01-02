# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_peace_party [street_war/war_peace_party.py]: any option (in 8 to 18 days)
# --- End of story links ---

# The hedge both sides now own.

EVENT = {
    "id": "home_shared_hedge",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Whose Turn Is the Hedge",
    "after": {"event": "war_peace_party", "in_days": [8, 18]},
    "conditions": {"flags": ["war_peace"]},
    "description": "Since the peace, the hedge between the street and the saucer has not stopped growing. Both sides call it shared, so neither has cut it. Nobody can find the saucer's door now. They've asked you.",
    "options": [
        {
            "label": "Trim it yourself",
            "description": "Somebody must.",
            "critical_success": "You clip it into the shape of two hands shaking. It is so good that both sides pay you to keep it up.",
            "success": "A neat hedge and a street at peace.",
            "mild_success": "Your half is neat. Which half that is causes talk.",
            "mild_failure": "You find a gnome in it who has been there since the war.",
            "failure": "You cut through something humming.",
            "critical_failure": "You cut it lopsided and both sides take it as a message.",
            "critical_failure_effects": {"social": -25},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Draw up a rota",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_chair_dries_out",
                                "option": "join_the_committee",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have committee training. Everyone signs, some of them in three places.",
                    "failure": "You call it a small committee. Two people turn up with shears on the same day.",
                },
            ],
            "description": "Alternate Sundays.",
            "critical_success": "The rota is so fair that it's framed in the village hall.",
            "success": "Everyone signs. Some of them in three places.",
            "mild_success": "It works for one Sunday.",
            "mild_failure": "The aliens don't have Sundays.",
            "failure": "Two people turn up with shears on the same day.",
            "critical_failure": "The rota starts the second Hedge Incident, for a short time.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Let it grow",
            "description": "It's a very peaceful hedge.",
            "critical_success": "It grows so thick that nobody can complain to anybody. Bliss.",
            "success": "The street learns to walk round.",
            "mild_success": "You lose the postman for an afternoon.",
            "mild_failure": "It takes your washing line.",
            "failure": "Both sides agree it's your fault.",
            "critical_failure": "It comes in through the letterbox.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Send the robot vacuum round it",
            "description": "It likes an edge to follow.",
            "critical_success": "It maps every root, finds the saucer's lost door and both sides pay a finder's fee.",
            "success": "It hoovers the trimmings as they fall. Both sides are charmed.",
            "mild_success": "It does the bottom foot very thoroughly.",
            "mild_failure": "It maps the hedge and refuses to come out.",
            "failure": "It blames one side for the leaves, aloud.",
            "critical_failure": "It goes in and comes out with a form to fill in.",
            "conditions": {
                "happened": [
                    {"event": "tech_robot_vacuum", "option": "let_it_clean", "outcome": "win"}
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
