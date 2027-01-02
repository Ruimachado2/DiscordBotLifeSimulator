# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_school_photo_cut [hairdressers/school_photo_cut.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The Photographs Arrive

EVENT = {
    "id": "hair_photos_arrive",
    "stages": ["teen", "young_adult"],
    "after": {"event": "hair_school_photo_cut", "in_days": [5, 12]},
    "title": "The Photographs Arrive",
    "description": "The photographs from the day after the Clipper Business have arrived, in a stiff brown envelope with a little window. Your family is waiting.",
    "options": [
        {
            "label": "Open it in front of everyone",
            "description": "Courage.",
            "critical_success": "You look magnificent. Your nan orders twelve.",
            "success": "A perfectly decent photo. It goes on the sideboard.",
            "mild_success": "Not too bad, if you half close your eyes. Your mum frames the one with her thumb over the worst bit.",
            "mild_failure": "Your dad laughs, stops, then starts again.",
            "failure": "It goes on the fridge, at eye level, for visitors.",
            "critical_failure": "It's been printed poster size by mistake.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_school_photo_cut",
                                "option": "let_them_do_it",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "The clipper damage somehow isn't in the picture. It goes on the sideboard.",
                    "failure": "The damage is in perfect focus. It goes on the fridge, at eye level, for visitors.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_school_photo_cut",
                                "option": "let_them_do_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A sharp, clean trim, on record for ever. It goes on the sideboard.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_school_photo_cut",
                                "option": "just_use_a_comb",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "critical_success": "Somehow the thing that went wrong at the flash looks deliberate, even daring. Your nan orders twelve.",
                    "success": "It's no portrait, but your mum says it's exactly like you. It goes on the sideboard.",
                    "mild_success": "Your mum finds the least bad one and frames it with her thumb over the worst bit.",
                    "failure": "There it is, the thing that went wrong at the flash, preserved for ever on the fridge.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "hair_school_photo_cut", "option": "do_theirs_instead"}
                        ]
                    },
                    "success": "You look lovely. Your mate, behind you in the group photo, looks like you cut their hair.",
                    "failure": "Everyone looks past your face to your mate's head and asks who did that.",
                },
            ],
        },
        {
            "label": "Intercept it",
            "description": "Get to the post first.",
            "critical_success": "You swap in a photo from when you were five and nobody notices for years.",
            "success": "You sneak it away to the back of a drawer.",
            "mild_success": "You hide it, but they've already seen the order form.",
            "mild_failure": "You're caught with the envelope up your jumper.",
            "failure": "You hide it in the bread bin. Breakfast is eventful.",
            "critical_failure": "You post it back to the school, which pins it in reception.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Draw on better hair",
            "description": "Felt tip. Steady hand.",
            "critical_success": "It's so well done that it goes in the yearbook as it is.",
            "success": "Nobody can tell unless they tilt it.",
            "mild_success": "You've given yourself quite a lot of hair. It's a look.",
            "mild_failure": "The pen is permanent and the wrong brown.",
            "failure": "The ink smears across your whole face.",
            "critical_failure": "You've drawn on your mum's copy, the only one she'd paid for.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
