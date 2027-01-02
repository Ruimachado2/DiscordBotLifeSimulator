# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hench_nans_birthday [henchperson/hench_nans_birthday.py]: any option except say_no_you_need_them_thursday on a win (in 4 to 10 days)
# --- End of story links ---

# Nan was grateful about that Thursday (hench_nans_birthday).

EVENT = {
    "id": "hench_nans_thank_you",
    "title": "A Parcel from {hench}'s Nan",
    "description": "A parcel arrives, addressed to 'THE BOSS'. It's from {hench}'s nan, a hundred and a bit, who hasn't forgotten that birthday.\n\nIt is ticking. {hench} says that's probably fine.",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "has_henchperson",
        ],
    },
    "once": True,
    "after": [
        {
            "event": "hench_nans_birthday",
            "option": "give_them_the_day_with_a_card",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
        {
            "event": "hench_nans_birthday",
            "option": "invite_yourself_to_the_party",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
        {
            "event": "hench_nans_birthday",
            "option": "send_a_singing_telegram",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
    ],
    "options": [
        {
            "label": "Open it",
            "description": "It would be rude not to.",
            "critical_success": "A carriage clock, and behind the back panel, Nan's emergency savings with a note: 'For looking after my little one.'",
            "success": "A very nice clock. {hench} beams every time it chimes.",
            "mild_success": "A clock that only chimes at three in the morning. Still, it was a kind thought.",
            "mild_failure": "An egg timer and half a lighthouse cake, no longer fresh.",
            "failure": "The cuckoo comes out at speed and gets you in the eye.",
            "critical_failure": "It's a metronome and it cannot be stopped. Nobody sleeps.",
            "effects": {
                "happiness": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Visit Nan to say thank you",
            "description": "Take {hench} and a cake.",
            "critical_success": "Nan teaches you both her secret scone recipe and three wrestling holds. A perfect afternoon.",
            "success": "A lovely visit. {hench} is quietly thrilled.",
            "mild_success": "Nice, though she thinks you're the milkman.",
            "mild_failure": "Nan's asleep. You sit very still for two hours.",
            "failure": "You sit on Nan's knitting.",
            "critical_failure": "Nan beats you at cards and takes your shoes.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "flags": [
                    "hench_loyalty_up",
                ],
            },
        },
        {
            "label": "Let {hench} keep it",
            "description": "It's their family.",
            "critical_success": "{hench} is so touched that they iron your socks without being asked, for a week.",
            "success": "{hench} is delighted. A very loyal afternoon.",
            "mild_success": "{hench} takes it, a little hurt on Nan's behalf.",
            "mild_failure": "{hench} says Nan will ask. Nan asks.",
            "failure": "{hench} thinks you didn't like it, and tells Nan.",
            "critical_failure": "Nan rings. You will never forget what she called you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
