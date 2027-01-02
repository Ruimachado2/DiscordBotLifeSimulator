# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_diving_board [swimming_baths/diving_board.py]: dive on a win (in 2 days)
# --- End of story links ---

# Someone Saw Your Dive

EVENT = {
    "id": "swim_talent_scout",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Someone Saw Your Dive",
    "description": "A small woman in a very large tracksuit has been asking round about your dive. She coaches the town's diving team, which currently has one member.",
    # Not once you're in the team already.
    "conditions": {
        "not_happened": [
            {"event": "swim_talent_scout", "option": "join_the_team", "outcome": "win"},
            {
                "event": "swim_talent_scout",
                "option": "show_her_your_flume_landing",
                "outcome": "critical_success",
            },
        ]
    },
    "after": {
        "event": "swim_diving_board",
        "option": "dive",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Join the team",
            "description": "That makes two.",
            "critical_success": "You're a natural. The team wins a regional shield and you're carried round the pool.",
            "success": "Training is hard and marvellous, and you've never felt fitter.",
            "mild_success": "You enjoy it, though the other member won't share the good board.",
            "mild_failure": "Early mornings, cold water, and a teammate who hums.",
            "failure": "Your first competition dive goes in sideways in front of judges.",
            "critical_failure": "You land on the only other member. The team is now zero.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Say it was just luck",
            "key": "say_it_was_a_fluke",
            "conduct": "honest",
            "description": "Honesty.",
            "critical_success": "She adores modesty and gives you a lifetime pass just for popping in.",
            "success": "She understands, and buys you a tea while she sighs.",
            "mild_success": "She accepts it, but calls now and then to check you're still sure.",
            "mild_failure": "She doesn't believe you and waits by the lockers.",
            "failure": "She takes it as a challenge and you're dragged up the board.",
            "critical_failure": "She tells everyone you're too good for the town. The town takes it badly.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
        },
        {
            "label": "Offer to be the mascot",
            "description": "Someone has to.",
            "critical_success": "Your dolphin costume becomes a local legend and the team gets fifty new members.",
            "success": "You jump about beautifully. Everyone is happier than ever.",
            "mild_success": "You're a decent mascot, although the head smells.",
            "mild_failure": "You can't see out and walk into the pool.",
            "failure": "The costume absorbs water and you're hauled out by three people.",
            "critical_failure": "The dolphin head comes off in front of a school trip and several children never recover.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
        },
        {
            "label": "Show her your flume landing",
            "description": "She should see everything you can do.",
            "critical_success": "You act out the whole Kraken landing on dry tiles. She signs you up as captain and writes 'fearless' twice.",
            "success": "She has heard about you and the flume. She offers you the good board before you've even asked.",
            "mild_success": "She admires it, but says the team dives into water, mostly on purpose.",
            "mild_failure": "You skid further than planned and finish among the floats.",
            "failure": "She says there is no medal for going head first down a tube, and takes her tracksuit elsewhere.",
            "critical_failure": "You demonstrate on the wet stairs and take her down with you.",
            "conditions": {
                "happened": [
                    {"event": "swim_big_slide", "option": "go_down_head_first", "outcome": "win"}
                ]
            },
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
