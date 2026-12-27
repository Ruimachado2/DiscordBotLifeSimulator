# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_runaway_gazebo [village_fete/runaway_gazebo.py]: grab_a_leg on a win (in 4 to 10 days)
# --- End of story links ---

# Follows bringing the runaway gazebo down.

EVENT = {
    "id": "fete_gazebo_warden",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "fete_runaway_gazebo",
        "option": "grab_a_leg",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "title": "Gazebo Warden",
    "description": "The committee saw you bring the gazebo down. They've presented you with a mallet, a bag of pegs and a title. There's a fresh breeze, and the gazebo is looking restless.",
    "options": [
        {
            "label": "Peg it down properly",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_chair_dries_out",
                                "option": "join_the_committee",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Solid as a church, and you can report it to the committee yourself.",
                    "failure": "The pegs come out one by one while you're eating a committee bun.",
                },
            ],
            "description": "Every single peg.",
            "critical_success": "A gale takes every other tent in the county. Yours doesn't move an inch, and you're photographed beside it.",
            "success": "Solid as a church. The tea goes undisturbed.",
            "mild_success": "It holds on three corners and flaps thoughtfully.",
            "mild_failure": "You peg your own trouser leg in.",
            "failure": "The pegs come out one by one while you're eating a bun.",
            "critical_failure": "You drive a peg through the water main. The fête now has a fountain.",
            "effects": {"happiness": "+S", "social": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sit on it all afternoon",
            "description": "The human paperweight.",
            "critical_success": "You doze, the sun shines, and grateful tea ladies keep a plate of cake at your elbow.",
            "success": "Nothing stirs. A very restful posting.",
            "mild_success": "You hold one leg while the other three discuss it.",
            "mild_failure": "You go up a few feet with it and come down in the hedge.",
            "failure": "A gust, a lurch, and you're in the jam display.",
            "critical_failure": "You and the gazebo visit the next village without being invited.",
            "effects": {"stress": "-M"},
            "checks": {"fitness": 1},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hand back the mallet",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_chair_dries_out",
                                "option": "join_the_committee",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "They understand, and minute it. Committee members should not also be wardens.",
                    "failure": "You're on the committee now, so there's nobody to hand it to but yourself. The gazebo takes off mid-sentence.",
                },
            ],
            "description": "You had one good day. Stop there.",
            "critical_success": "They accept with such respect that they keep the title for you, and throw in a hamper.",
            "success": "They understand. Legends should retire early.",
            "mild_success": "They take the mallet and leave you the pegs.",
            "mild_failure": "They say there's nobody else, and stare.",
            "failure": "The gazebo takes off while you're mid-sentence, and everyone looks at you.",
            "critical_failure": "You drop the mallet on the chair's foot.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Put your ferret to work",
            "description": "Your client needs the exposure.",
            "critical_success": "It guards every peg so fiercely that people pay to watch.",
            "success": "One ferret, no loose pegs, a happy crowd.",
            "mild_success": "It guards one peg and sleeps on it.",
            "mild_failure": "It digs up a peg to see what's under it.",
            "failure": "It runs up the gazebo and the gazebo takes this badly.",
            "critical_failure": "It gnaws every guy rope through.",
            "conditions": {
                "happened": [
                    {
                        "event": "fete_ferret_fan",
                        "option": "become_the_ferret_s_manager",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
