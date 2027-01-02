# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_first_strike [street_war/war_first_strike.py]: stand_with_the_street (next day)
# Always books:
#   war_leak [street_war/war_leak.py]: any option (next day)
# --- End of story links ---

# The Street War, part three, street side (after war_first_strike, "Stand with
# the street"): the street gets ready. Leads to war_leak.

EVENT = {
    "id": "war_muster",
    "title": "Operation Bin Lid",
    "description": (
        "The village hall has been turned into a war room. There's a map of Cherry Close "
        "on a trestle table, a tea urn on a plinth and a flip chart that says "
        "'OBJECTIVES' with only one thing under it: 'Swan'.\n\n"
        "Mr Pemberton, in a beret, taps the map. 'Right,' he says. 'We hold the cul-de-sac. "
        "We hold the bins. We hold, above all, the line.' Nobody knows what the line is. "
        "Everyone nods."
    ),
    "followup_only": True,
    "conditions": {"flags": ["war_side_street"]},
    "options": [
        {
            "label": "Build a bunting barricade",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_shed_build",
                                "option": "build_it_alone",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A person who built a shed alone finds a barricade easy. The aliens go round it, very politely.",
                },
            ],
            "description": "Bunting is strong. Nobody can get through bunting.",
            "critical_success": "The barricade is a masterpiece: bunting, bin lids and a tasteful trestle. A passing tractor beam bounces off it. Mr Pemberton cries.",
            "success": "The barricade goes up in an hour and holds up beautifully. The aliens go round it, very politely.",
            "mild_success": "The barricade stands, if you don't lean on it, or look at it, or have an opinion.",
            "mild_failure": "The barricade falls over the first time someone sneezes. You rebuild it, slightly smaller.",
            "failure": "The barricade collapses on the fête committee. The fête committee want a word with you about the 'incident'.",
            "critical_failure": "The bunting tangles into a net and lifts three neighbours off the ground. They stay up there for an hour, shouting 'tactically'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Convert the fête's gnome catapult",
            "description": "It's the only big weapon the street has. It was built for tombola prizes.",
            "critical_success": "The catapult sends a gnome clean over the saucer, who lands back on its feet and gives a salute. Everyone is so cheered up that the street sings.",
            "success": "The catapult works. A gnome sails over the hedge and lands, with a polite thud, on the saucer's doormat. The aliens file a complaint.",
            "mild_success": "The catapult works, in the sense that something flies. A gnome ends up in a tree. The tree is not an alien.",
            "mild_failure": "The gnome flies backwards. It's the right direction for the wrong target, and number 4 loses a window.",
            "failure": "The catapult launches a tombola prize at a surprised vicar. He's fine, but he'll be telling this story for years.",
            "critical_failure": "The catapult snaps, and the beam lands on your foot. You hear a loud crack, then a quiet 'oh' from the street.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -20, "stress": "+S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Organise a night watch rota",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "has_henchperson",
                        ],
                    },
                    "success": "{hench} takes your shift, so you get a whole night's sleep and the credit.",
                    "mild_success": "{hench} takes the worst hours and asks to be paid back for biscuits. The rota holds.",
                },
            ],
            "description": "Somebody should be awake. It could be you, with a flask.",
            "critical_success": "The rota works perfectly. Every shift has a flask, a deckchair and a stern look. Nobody sleeps, and nobody minds.",
            "success": "The rota works. You get the late shift, a flask and a view. The aliens do nothing, apart from wave.",
            "mild_success": "The rota works if you don't count the Tuesday shift, which is mostly sleeping.",
            "mild_failure": "Half the street signs up, and the other half signs up for the same shift. There's a lot of tea and no watching.",
            "failure": "You fall asleep on watch. Znarf brings you a blanket and a note. The note says 'tea?'. The street has seen.",
            "critical_failure": "You fall asleep on watch, and wake up to find you've been beamed up, tucked in and sent back. The street saw everything.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Write the saucer a Strongly Worded Letter",
            "description": "It's three pages long, with a footnote. The footnote has a footnote.",
            "difficulty": "easy",
            "critical_success": "The letter is so strongly worded that Znarf reads it aloud, in tears. He apologises for the swan. The street is delighted. You've won a battle with a stamp.",
            "success": "The letter is delivered by hand. Znarf reads it, nods and returns it with corrections in green ink. You're a little proud.",
            "mild_success": "Znarf sends back a receipt. It says 'RECEIVED'. That's a win, kind of.",
            "mild_failure": "Znarf replies in a language made entirely of exclamation marks. You have the letter translated. It says 'ok'.",
            "failure": "The letter goes to the wrong address. It's now at number 7, who read it, agreed with every word and want to join up.",
            "critical_failure": "The letter is read out in full at the parish meeting, including the footnote about the footnote, by the vicar.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
    ],
}
