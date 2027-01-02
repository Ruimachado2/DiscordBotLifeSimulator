# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_moat_wars [seaside/moat_wars.py]: out_build_him on a win (in 5 to 14 days); sabotage_the_drawbridge on a loss (in 5 to 14 days)
# --- End of story links ---

# The Engineer's Blueprint

EVENT = {
    "id": "sea_moat_rematch",
    "title": "The Engineer's Blueprint",
    "after": [
        {"event": "sea_moat_wars", "option": "out_build_him", "outcome": "win", "in_days": [5, 14]},
        {
            "event": "sea_moat_wars",
            "option": "sabotage_the_drawbridge",
            "outcome": "loss",
            "in_days": [5, 14],
        },
    ],
    "once": True,
    "description": "A long tube arrives in the post. Inside is a blueprint of a sandcastle with two drawbridges and the words 'I have not forgotten. Next low tide.' It is signed by the retired engineer.",
    "options": [
        {
            "label": "Send back a better plan",
            "description": "Ruler, pencil, pride.",
            "critical_success": "He is so impressed that he resigns as your rival and sends you his prize money from 1987.",
            "success": "He writes back: 'Outstanding.' You frame it.",
            "mild_success": "He finds only two faults.",
            "mild_failure": "He returns it marked in red.",
            "failure": "Your moat, he points out, would flood a village.",
            "critical_failure": "He has your plan enlarged and pinned up as a warning.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Practise in the garden",
            "description": "With a bag of builder's sand.",
            "critical_success": "Your castle is so good that the neighbours queue to see it.",
            "success": "A fine afternoon's digging. You are ready.",
            "mild_success": "One turret stands.",
            "mild_failure": "Rain.",
            "failure": "You hurt a muscle while digging.",
            "critical_failure": "The cats of the whole street find your sand.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Give up, by post",
            "key": "surrender_by_return_of_post",
            "description": "A white flag the size of a stamp.",
            "critical_success": "He is so moved that he sends you a tin of shortbread and his best spade.",
            "success": "He accepts, with honour.",
            "mild_success": "He accepts, smugly.",
            "mild_failure": "He refuses your surrender.",
            "failure": "He sends a list of rules for your surrender.",
            "critical_failure": "He tells the whole of Little Bracing.",
            "critical_failure_effects": {"social": -25},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
