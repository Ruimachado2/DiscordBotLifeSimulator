# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_shifty_true_story [conduct/shifty_wolf.py]: put_a_cone_next_to_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_shifty_true_story, when "put_a_cone_next_to_it" went well.

EVENT = {
    "id": "after_conduct_shifty_true_story",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_shifty_true_story",
        "option": "put_a_cone_next_to_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_shifty"]},
    "title": "The Cone Authority",
    "description": "Your single cone by the humming hole did the trick. Word has reached the council that you have **a gift with cones**, and a man in a high-visibility waistcoat has arrived to offer you one of your own, with a hat.",
    "options": [
        {
            "label": "Take the hat",
            "description": "Become Deputy Cone Officer.",
            "critical_success": "You cone off the town so beautifully that there's a bonus, and nobody has been so obeyed in years.",
            "success": "A few paid mornings, and people do exactly what you put down.",
            "mild_success": "You're in charge of one lay-by.",
            "mild_failure": "You cone yourself in.",
            "failure": "Your cones block the mayor's car all day.",
            "critical_failure": "The geese seize the cones and you're billed for the set.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"success": {"council": "+1"}, "failure": {"council": "-1"}},
        },
        {
            "label": "Use it for your own ends",
            "description": "One cone outside your own door.",
            "critical_success": "You have the finest parking and the quietest doorstep in the county, and a man pays to borrow it.",
            "success": "Nobody bothers you. The cone is all-powerful.",
            "mild_success": "It works until somebody moves it an inch.",
            "mild_failure": "The postie won't cross it, and nor will your shopping.",
            "failure": "It's reported as an unlicensed cone.",
            "critical_failure": "The council digs up your step, because there's a cone there.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Decline and explain",
            "description": "It was never about the cone. There was a hole.",
            "critical_success": "He believes you. He actually believes you. You have to sit down on the kerb, you're so happy.",
            "success": "He writes 'hole' in his book and underlines it. It's something.",
            "mild_success": "He says, 'Ooh, good one,' but kindly.",
            "mild_failure": "He leaves the hat anyway, with an invoice.",
            "failure": "He takes it as an insult to cones.",
            "critical_failure": "He goes to check and you have to fetch him back by the ankles.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
