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
    "description": "You **grabbed a handful from down the sofa** and came up richer. Tonight the sofa jingles, coughs politely and pushes out a tiny handwritten invoice.",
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
            "label": "Dispute the invoice",
            "description": "Finders keepers",
            "critical_success": "You argue so well that the sofa apologises and gives you a bonus handful.",
            "success": "It backs down with a grumbling creak.",
            "mild_success": "You agree to split the difference in crisps.",
            "mild_failure": "It sulks and goes lumpy.",
            "failure": "It eats the remote as security.",
            "critical_failure": "It tips you off, keeps the cushion and you land on the floor, hard.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Climb in and negotiate",
            "description": "Go to the source",
            "critical_success": "Down there is a glittering cavern and a grateful keeper who lets you fill your pockets.",
            "success": "You strike a fair bargain in the dark and climb out with a few coins.",
            "mild_success": "You climb out covered in fluff, with nothing agreed.",
            "mild_failure": "You get stuck to the waist.",
            "failure": "You lose a shoe to the depths.",
            "critical_failure": "You spend a whole night down there with only the old crisp for company.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
