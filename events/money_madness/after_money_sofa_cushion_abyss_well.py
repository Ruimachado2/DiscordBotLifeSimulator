# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_sofa_cushion_abyss [money_madness/sofa_cushion_abyss.py]: grab_a_handful_and_pull_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_sofa_cushion_abyss, when "grab_a_handful_and_pull_out" went well.

EVENT = {
    "id": "after_money_sofa_cushion_abyss_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_sofa_cushion_abyss",
        "option": "grab_a_handful_and_pull_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Something Wants Change",
    "description": "You **grabbed a handful of coins from inside the sofa** and came away richer. Tonight the sofa jingles, coughs politely and pushes out a tiny handwritten bill.",
    "options": [
        {
            "label": "Pay it back",
            "description": "With a little interest",
            "critical_success": "The sofa is so moved that it returns your payment with an old gold coin and your lost keys.",
            "success": "You feed it the coins and it purrs. A good relationship.",
            "mild_success": "It takes the money and asks if there's any more.",
            "mild_failure": "It says you're short and holds your sleeve.",
            "failure": "You overpay and it keeps the lot.",
            "critical_failure": "It swallows your whole wallet.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Argue about the bill",
            "key": "dispute_the_invoice",
            "description": "If you find it, you keep it",
            "critical_success": "You argue so well that the sofa apologises and gives you a bonus handful.",
            "success": "It backs down with a grumbling creak.",
            "mild_success": "You agree to split the difference in crisps.",
            "mild_failure": "It sulks and goes lumpy.",
            "failure": "It eats the remote and will not give it back until you pay.",
            "critical_failure": "It tips you off, keeps the cushion and you land hard on the floor.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Climb in and negotiate",
            "description": "Go to where the money is",
            "critical_success": "Down there is a shining cave, and its grateful keeper lets you fill your pockets.",
            "success": "You strike a fair bargain in the dark and climb out with a few coins.",
            "mild_success": "You climb out covered in fluff, with nothing agreed.",
            "mild_failure": "You get stuck to the waist.",
            "failure": "You lose a shoe to the depths.",
            "critical_failure": "You spend a whole night down there with only an old crisp for company.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
