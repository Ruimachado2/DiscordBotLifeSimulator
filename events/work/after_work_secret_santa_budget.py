# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_secret_santa_budget [work/secret_santa_budget.py]: make_something_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_secret_santa_budget, when "make_something_yourself" went badly.

EVENT = {
    "id": "after_work_secret_santa_budget",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_secret_santa_budget",
        "option": "make_something_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Brenda Strikes Back",
    "description": "Brenda hasn't forgotten **the homemade reindeer** and all its troubles. A parcel arrives. Inside is a knitting needle, a bag of felt and a note: 'Do it again. Properly. I'll help.'",
    "options": [
        {
            "label": "Accept the lesson",
            "description": "Sit at her kitchen table.",
            "critical_success": "Your new reindeer is superb and she sells a dozen at the market, splitting the money with you.",
            "success": "A reindeer with two antlers. She almost smiles.",
            "mild_success": "One and a half antlers. Progress.",
            "mild_failure": "She pulls out every stitch you make.",
            "failure": "You stitch yourself to her tablecloth.",
            "critical_failure": "You glue the felt, the cloth and everything else to the floor in one big lump.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Buy one and say you made it",
            "key": "buy_one_and_pass_it_off",
            "description": "Shops make excellent reindeer.",
            "critical_success": "She praises your astonishing progress and gives you a tin of shortbread and a fiver.",
            "success": "She's fooled, and quietly pleased.",
            "mild_success": "She says it's suspiciously tidy.",
            "mild_failure": "You left the label on.",
            "failure": "She made the shop ones herself, as a second job.",
            "critical_failure": "She drags you back to the shop and you pay for every reindeer you've breathed on.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask what she does enjoy",
            "description": "Nobody ever has.",
            "critical_success": "It's sea shanties. She takes you along, you both sing and you win the meat raffle.",
            "success": "She likes quiet, and you share some. It's lovely.",
            "mild_success": "She says she'll think about it.",
            "mild_failure": "She enjoys filing, and you've offered to help.",
            "failure": "She enjoys criticising, and starts right away.",
            "critical_failure": "She enjoys very long walks in sleet, starting now.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
