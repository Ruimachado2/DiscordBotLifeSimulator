# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_high_lightbulb [home_life/after_home_high_lightbulb.py]: lend_it_with_good_grace on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_high_lightbulb, when "lend_it_with_good_grace" went badly.

EVENT = {
    "id": "then_home_high_lightbulb",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_high_lightbulb",
        "option": "lend_it_with_good_grace",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Making Amends",
    "description": "Lending something to your neighbour went badly. This morning they are on the step looking a bit ashamed, with **an offer to make it up to you**.",
    "options": [
        {
            "label": "Let them fix your gutter",
            "description": "They do have the ladder",
            "critical_success": "They fix the gutter, the gate and a squeak you'd stopped noticing, and won't take a penny.",
            "success": "A clear gutter and a fresh start.",
            "mild_success": "The gutter is mostly clear. The lecture comes free.",
            "mild_failure": "They move the leaves from one end to the other.",
            "failure": "The gutter comes off in their hand.",
            "critical_failure": "Ladder, gutter and neighbour all end up in your flower bed.",
            "effects": {"happiness": "+S", "social": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Ask for a home-made tea",
            "description": "Let them say sorry with food",
            "critical_success": "It's a feast, with seconds wrapped up for later, and you part as real friends.",
            "success": "A very good pie, and all is forgiven.",
            "mild_success": "The pie is fine and the conversation is long.",
            "mild_failure": "The pastry is hard enough to hold a door open.",
            "failure": "You chip a tooth on something and pay to have it seen to.",
            "critical_failure": "The whole evening is slides of their ladder.",
            "effects": {"happiness": "+S", "health": "+XS", "social": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Tell them to forget it",
            "description": "Being kind costs nothing",
            "critical_success": "They're so touched that they tell the whole street what a marvel you are.",
            "success": "They shake your hand, hugely relieved.",
            "mild_success": "They forget it, though they mention forgetting it.",
            "mild_failure": "They insist on explaining how it wasn't really their fault.",
            "failure": "They take 'forget it' to mean they can borrow something else.",
            "critical_failure": "They agree it was nothing, and it was probably your fault anyway.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
