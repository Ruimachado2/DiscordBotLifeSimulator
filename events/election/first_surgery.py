# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_polling_day [election/polling_day.py]: any option except concede_to_the_goat_early on a win (in 4 to 9 days)
# --- End of story links ---

# The councillor's first week, after winning the election.

EVENT = {
    "id": "election_first_surgery",
    "faction": "council",
    "title": "Bring Me Your Problems",
    "description": "Your first day of hearing people's problems as a councillor, in the library, behind a folding table. There is a queue. At the front is a woman with a photograph of a pothole. Behind her, chewing the queue barrier, is former Councillor Bramble.",
    "stages": [
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "elected_councillor",
        ],
    },
    "once": True,
    "after": [
        {
            "event": "election_polling_day",
            "option": "wait_for_the_count_with_dignity",
            "outcome": "win",
            "in_days": [
                4,
                9,
            ],
        },
        {
            "event": "election_polling_day",
            "option": "rally_the_crowd_with_your_slogan",
            "outcome": "win",
            "in_days": [
                4,
                9,
            ],
        },
        {
            "event": "election_polling_day",
            "option": "ride_your_good_name",
            "outcome": "win",
            "in_days": [
                4,
                9,
            ],
        },
        {
            "event": "election_polling_day",
            "option": "throw_a_victory_parade_before_the_count",
            "outcome": "win",
            "in_days": [
                4,
                9,
            ],
        },
        {
            "event": "election_polling_day",
            "option": "call_in_the_dead_vote",
            "outcome": "win",
            "in_days": [
                4,
                9,
            ],
        },
    ],
    "options": [
        {
            "label": "Fix the pothole yourself",
            "description": "With a bag of tarmac and a spoon.",
            "critical_success": "It is the finest repair the town has ever seen. People drive over it for pleasure, and you are unbeatable now.",
            "success": "The pothole is filled. The woman shakes your hand for a full minute.",
            "mild_success": "It's filled, a bit higher than the road. She says it'll do.",
            "mild_failure": "It's the wrong pothole.",
            "failure": "It rains, and your repair washes away down the drain.",
            "critical_failure": "You tarmac your own shoe to the high street.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                    "neighbours": "+1",
                },
            },
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Form a committee",
            "description": "The council way.",
            "critical_success": "The committee actually works. The council is so astonished that it raises your pay.",
            "success": "A sensible committee with sensible biscuits. The council approves.",
            "mild_success": "The committee agrees to meet again about meeting.",
            "mild_failure": "Nobody turns up but the goat.",
            "failure": "The committee votes to keep the pothole for its heritage value.",
            "critical_failure": "The committee removes you from the committee.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
        {
            "label": "Ask Bramble how he did it",
            "description": "Forty-one years. He knows things.",
            "critical_success": "The goat walks you to a filing cabinet containing every answer the town has ever needed. You are now formidable.",
            "success": "Bramble stares at you until you understand. Somehow you do.",
            "mild_success": "He gives you one look, which covers about half of it.",
            "mild_failure": "He eats the photograph.",
            "failure": "He refuses to tell you anything. It's against the rules, apparently.",
            "critical_failure": "He announces, with one bleat, that he is standing again.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+XS",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "election_hustings",
                                "option": "debate_the_goat_head_on",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "failure": "He remembers what you called him at the hustings. 'Jumped-up lawnmower', says his whole face.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "election_hustings",
                                "option": "debate_the_goat_head_on",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "He remembers the debate. After a long, pointed stare he decides you fought fairly enough, and you understand everything.",
                },
            ],
        },
        {
            "label": "Recruit the gazebo team",
            "description": "You know people who can put up a gazebo.",
            "conditions": {
                "happened": [
                    {"event": "fete_runaway_gazebo", "option": "grab_a_leg", "outcome": "win"}
                ]
            },
            "critical_success": "The committee turns out with mallets and fixes three potholes and a bench before lunch.",
            "success": "They fill the pothole and put a small gazebo over it while it sets.",
            "mild_success": "They fill most of it.",
            "mild_failure": "They only bring pegs.",
            "failure": "The gazebo gets loose in the library.",
            "critical_failure": "The gazebo leaves with the woman's photograph, the queue barrier and Bramble.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "sets": {"rep": {"council": "+1", "neighbours": "+1"}},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
