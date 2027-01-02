# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_the_nomination [election/the_nomination.py]: stand_for_election (next day)
# May book:
#   election_leaflet_war [election/leaflet_war.py]: any option except withdraw_quietly (next day)
# --- End of story links ---

# Running for the Council, part two (after election_the_nomination): the
# campaign launch. A slogan (election_slogan) or an endorsement
# (election_endorsed) helps later; leads to election_leaflet_war.

EVENT = {
    "id": "election_campaign_launch",
    "faction": "council",
    "title": "The Campaign Launch",
    "description": (
        "Your campaign launches today in the village hall, in front of eleven people, "
        "a tea urn and a reporter from the local paper who is mainly here for the "
        "biscuits.\n\n"
        "Councillor Bramble's campaign launched this morning. It was the goat standing "
        "in a field. The polls have it at 94%."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Unveil a catchy slogan",
            "description": "Short and strong. It should rhyme, if possible.",
            "critical_success": "'FEWER GOATS, MORE BOATS.' Nobody knows what it means. Everybody chants it. It's on a mug by teatime.",
            "success": "'A Human for the Humans.' Simple, true and printed on two hundred badges. The hall claps.",
            "mild_success": "'Vote for Me, I'm Not a Goat.' It's not poetry, but people remember it.",
            "mild_failure": "Your slogan is so long it needs two banners and a break in the middle. Nobody remembers the end.",
            "failure": "The banner is printed with a mistake: 'VOTE FOR ME, I'M NOT A GOAT?' People start to wonder.",
            "critical_failure": "You unveil the banner and the goat is standing behind it, eating it. The photo is on every front page.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_slogan"]},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_accidental_mayor"}]},
                    "success": "'Experienced. Human. Once Mayor of 38.' Two hundred badges, and the hall claps.",
                    "failure": "The reporter has rung Little Puddlecombe. The headline is about the goat you took the job from.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_sponge_stocks",
                                "option": "step_in_bravely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Half the hall has thrown a wet sponge at you and liked how you took it. The slogan goes on two hundred badges.",
                    "failure": "'Weren't you the one in the stocks?' asks the reporter, and that becomes the story, under the mistake on your banner.",
                },
            ],
        },
        {
            "label": "Win over the knitting circle",
            "description": "The most feared group of voters in town.",
            "critical_success": "The knitting circle endorses you, knits you a campaign jumper and threatens anyone who disagrees. You are unstoppable.",
            "success": "After two hours of scones and a pattern you didn't follow, the knitting circle endorses you. That's forty votes.",
            "mild_success": "The knitting circle endorses you, a bit grudgingly. One of them still has a goat tea cosy.",
            "mild_failure": "You drop a stitch. The room goes silent. The knitting circle stays neutral, coldly.",
            "failure": "You call it 'a bit of a hobby'. The whole knitting circle turns its back on you together.",
            "critical_failure": "You sit on Mr Pemberton's needles. The knitting circle knits the goat a sash that says 'NOT THEM'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_endorsed"]},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "item_nans_costume",
                        ],
                    },
                    "success": "You wear Nan's knitted costume. The knitting circle examines every stitch and endorses you on the spot.",
                    "mild_success": "They admire the costume more than the policies, but it gets you most of the circle.",
                    "failure": "You wear Nan's costume. They find a dropped stitch and hold you responsible.",
                },
            ],
        },
        {
            "label": "Ask your mentor to back you",
            "description": "A word from someone wise goes a long way.",
            "conditions": {"cast": {"mentor": "met"}},
            "critical_success": "Your mentor gives a speech so moving the reporter forgets the biscuits. You have a powerful endorsement.",
            "success": "Your mentor stands up, says 'This one's all right', and sits down. It's enough. You're endorsed.",
            "mild_success": "Your mentor backs you, though they keep calling you by the wrong name. Still counts.",
            "mild_failure": "Your mentor says they 'don't get involved in politics', then asks if they can stroke the goat.",
            "failure": "Your mentor says no, kindly but firmly, and makes you a cup of tea about it.",
            "critical_failure": "Your mentor turns out to have been the goat's campaign manager since 1985. Awkward.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["election_endorsed"], "cast": {"mentor": "+1"}},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
        },
        {
            "label": "Withdraw quietly",
            "description": "It was a lovely idea. It really was.",
            "critical_success": "You withdraw with such dignity that the goat sends you a card. It's mostly eaten, but the thought is there.",
            "success": "You take your name off the ballot. The clerk understands. The goat doesn't look up.",
            "mild_success": "You withdraw. A bit of you is relieved. A bit of you will always wonder.",
            "mild_failure": "You withdraw, but the ballot papers are already printed. Your name stays on, with a sad little line through it.",
            "failure": "You withdraw, and the paper runs it as 'CANDIDATE FLEES GOAT'.",
            "critical_failure": "You withdraw, and the goat's campaign van does a lap of honour round your house. Twice.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["-election_candidate"]},
            "failure_sets": {"flags": ["-election_candidate"]},
        },
        {
            "label": "Juggle your way through the speech",
            "description": "A goat can stand in a field. Can it do this?",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "You deliver the whole speech on one wheel without dropping a single egg. The reporter leaves the biscuits. 'UNBALANCED? NOT THIS CANDIDATE,' says the front page.",
            "success": "Eleven people become forty as word gets round. You're endorsed by the man who runs the tea urn, and he has influence.",
            "mild_success": "Nobody hears a word of the speech, but they'll remember your face, and the cabbage.",
            "mild_failure": "They enjoy the juggling and ask if you're available for parties. Nobody mentions voting.",
            "failure": "You drop an egg on the reporter's notebook. The story is mostly about that.",
            "critical_failure": "You ride off the front of the stage into the tea urn. The goat's poll rating goes up to 97%.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_endorsed"]},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
            "critical_failure_effects": {"health": -25, "social": -20},
        },
        {
            "label": "Turn the launch into a gig",
            "description": "Policies are better with drums.",
            "critical_failure": "You smash the tea urn like a guitar. It's in the paper.",
            "failure": "A horrible screech from the speakers empties the hall.",
            "mild_failure": "They love your old popular song and boo the policies.",
            "mild_success": "A decent gig. Someone remembers there's an election.",
            "success": "The hall is packed and dancing. Nobody hears a policy, and they all back you.",
            "critical_success": "Three hundred people, one encore, and the goat crowd-surfing. Nobody hears a word and everybody's voting.",
            "conditions": {
                "flags": ["signed_rockstar"],
            },
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "flags": ["election_endorsed"],
            },
            "followup": {
                "event": "election_leaflet_war",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "election_leaflet_war",
                "in_days": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
        },
        {
            "label": "Take on Madam Elvira as your adviser",
            "description": "She's been growing in this town longer than the council has existed.",
            "critical_failure": "She tells the hall what you said about them in private.",
            "failure": "She speaks for two hours and it's about moss.",
            "mild_failure": "Her advice is to stand still and wait ten years.",
            "mild_success": "A sensible tip or two.",
            "success": "She knows everybody's secrets and uses them kindly.",
            "critical_success": "The hall can't stop listening. Supporters queue up by her trunk.",
            "conditions": {
                "cast": {
                    "tree": {
                        "min": 1,
                    },
                },
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["election_endorsed"],
            },
            "followup": {
                "event": "election_leaflet_war",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "election_leaflet_war",
                "in_days": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}
