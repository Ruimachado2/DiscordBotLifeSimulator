# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_contested_bench [the_park/contested_bench.py]: offer_to_share on a win (in 5 to 12 days)
# --- End of story links ---

# The man with the flask keeps your place.

EVENT = {
    "id": "park_flask_man",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "He's Saved You the Sunny End",
    "after": {
        "event": "park_contested_bench",
        "option": "offer_to_share",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "description": "The man with the tartan flask is back on the bench you shared. He has put his hat on the sunny end to keep it for you, and he has been doing this, he says, since Tuesday.",
    "options": [
        {
            "label": "Sit and have a cup",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_jogger_lesson",
                                "option": "teach_him_to_walk",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your walking pupil goes by, very slowly, and waves. The man with the flask approves. A lovely hour.",
                    "mild_failure": "Your walking pupil stops to say hello and you knock the flask over. He says it's fine. It isn't.",
                },
            ],
            "description": "It would be rude not to.",
            "critical_success": "The tea is superb, the silence is better, and he slips you a winning tip for the meat raffle.",
            "success": "You pass a lovely hour saying almost nothing.",
            "mild_success": "The tea is too strong, but the sun's nice.",
            "mild_failure": "You knock the flask over. He says it's fine in a voice that says it isn't.",
            "failure": "He has saved up four days of things to say.",
            "critical_failure": "You sit on the hat.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Bring biscuits next time",
            "conduct": "kind",
            "description": "Pay your share of the bench.",
            "critical_success": "Your biscuits are so good that he declares the bench yours jointly and scratches both sets of initials into it.",
            "success": "He approves of the biscuits and dunks solemnly.",
            "mild_success": "He takes one and pockets two for later.",
            "mild_failure": "You brought the kind he hates.",
            "failure": "A pigeon gets the packet.",
            "critical_failure": "He breaks a tooth and you get the blame.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "money": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Walk on by",
            "description": "One bench was plenty.",
            "critical_success": "He understands entirely and posts you the flask's recipe.",
            "success": "You give him a friendly wave and carry on.",
            "mild_success": "He looks a bit small on the bench as you go.",
            "mild_failure": "He calls after you, at length, across the park.",
            "failure": "He takes the hat off your end very slowly while looking at you.",
            "critical_failure": "He tells the whole park you've left him for someone else.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
        },
    ],
}
