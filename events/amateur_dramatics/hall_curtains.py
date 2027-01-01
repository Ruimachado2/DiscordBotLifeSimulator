# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_costume_cupboard [amateur_dramatics/costume_cupboard.py]: sew_your_own on high failure (in 3 to 9 days)
# --- End of story links ---

# The Hall Would Like Curtains

EVENT = {
    "id": "play_hall_curtains",
    "title": "The Hall Would Like Curtains",
    "description": "The hall committee has met about the curtains, which you're still associated with. The windows are bare, the yoga class is complaining and they'd like to know your plans.",
    "after": {
        "event": "play_costume_cupboard",
        "option": "sew_your_own",
        "outcome": "failure",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Buy new ones",
            "description": "Pay and be free.",
            "critical_success": "You find a perfect pair at a sale for next to nothing, and the committee puts up a plaque.",
            "success": "Handsome curtains. You're forgiven.",
            "mild_success": "They're up, two inches short.",
            "mild_failure": "Wrong size. You go back twice.",
            "failure": "They're the wrong everything, and no returns.",
            "critical_failure": "You buy shower curtains by mistake, a lot of them.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Give back the coat",
            "description": "Unsew it, stitch by stitch.",
            "critical_success": "They go back up looking better than before, with a tasteful sleeve as a tie-back.",
            "success": "Curtains again. Nobody would know.",
            "mild_success": "Curtains, with a collar.",
            "mild_failure": "One goes back. One stays a coat.",
            "failure": "You sew yourself to the hem.",
            "critical_failure": "You sew the two curtains to each other and the yoga class inside them.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "difficulty": "hard",
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Call them a lighting effect",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_mints_run_out",
                                "option": "bring_the_good_mints",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The spotlight, well supplied with mints, makes the bare window look marvellous. They accept it for the season.",
                    "failure": "The spotlight picks you out at the window, and you're made to stand there in a sheet.",
                },
            ],
            "description": "The bare window look.",
            "critical_success": "The committee is so taken with the idea that they remove the rest.",
            "success": "They accept it for the season.",
            "mild_success": "They accept it until Tuesday.",
            "mild_failure": "The yoga class doesn't.",
            "failure": "You're made to stand at the window in a sheet.",
            "critical_failure": "You're banned from the hall kitchen, the hall and the hall's car park.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
