# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_crew [heist/the_crew.py]: any option except back_out_now (next day)
# Always books:
#   heist_the_night [heist/the_night.py]: any option (next day)
# --- End of story links ---

# The Heist, part three (after heist_the_crew): case the marquee. Success
# can get the blueprints; sloppy work makes the village suspicious. Leads to
# heist_the_night.

EVENT = {
    "id": "heist_casing_the_joint",
    "title": "Casing the Marquee",
    "description": (
        "The village show marquee is up on the green. It's big, white and flappy, and "
        "inside, on a velvet cushion, sits the Golden Marrow. It glows. It might be "
        "humming.\n\n"
        "Guarding it is Mr Throgmorton, ninety, with a deckchair and a whistle. Gary says "
        "you need to know every tent peg before Saturday."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Pose as a show judge",
            "description": "A clipboard and a serious face open every door.",
            "critical_success": "You walk in with a clipboard and they give you a rosette, a cup of tea and a full map of the marquee. Now you have the plans.",
            "success": "Nobody questions the clipboard. You sketch every tent peg and the trophy cabinet. You have the plans.",
            "mild_success": "You get a rough sketch before a real judge turns up. It's a bit wobbly, but it's a plan.",
            "mild_failure": "A real judge asks which category you're judging. You say 'marrows, generally'. People are looking at you now.",
            "failure": "You're asked to judge the jam. You give first prize to a jar of mustard. Everyone remembers your face.",
            "critical_failure": "You judge the jam, the scones and a toddler before security walks you out. Your photo is now on the committee noticeboard.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["heist_blueprints"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_the_night", "in_days": 1},
            "failure_followup": {"event": "heist_the_night", "in_days": 1},
        },
        {
            "label": "Get the plans from Dennis",
            "description": "Your inside man knows where every tent rope goes.",
            "critical_success": "Dennis hands over the official marquee plans, laminated, with the alarm codes written at the side. What a good friend.",
            "success": "Dennis draws you a perfect map on a beer mat. You have the plans.",
            "mild_success": "Dennis's map is mostly accurate, apart from the bit labelled 'dragons'. Good enough.",
            "mild_failure": "Dennis's map turns out to be the car park. And his uncle saw him drawing it.",
            "failure": "Dennis gets caught photocopying the plans. Questions are being asked.",
            "critical_failure": "Dennis faxes the plans to the police station by mistake. The village is buzzing.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "conditions": {"flags": ["heist_inside_man"]},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["heist_blueprints"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_the_night", "in_days": 1},
            "failure_followup": {"event": "heist_the_night", "in_days": 1},
        },
        {
            "label": "Enter a marrow of your own as cover",
            "description": "Buy a big one, call it home-grown, wander about freely.",
            "critical_success": "Your shop-bought marrow wins third prize. You get backstage access and a full look at the cabinet. Plans, and a rosette.",
            "success": "As an entrant you can walk round the marquee all day. You map every corner. You have the plans.",
            "mild_success": "You get a decent look around before someone asks about your growing methods. It's a plan.",
            "mild_failure": "The judges spot the supermarket sticker on your marrow. You're disqualified, and remembered.",
            "failure": "Your marrow rolls off the table and into the trophy cabinet. Everyone stares at you, and at the cabinet.",
            "critical_failure": "Your marrow is declared 'suspiciously perfect' and sent away for testing. So are you, nearly.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["heist_blueprints"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_the_night", "in_days": 1},
            "failure_followup": {"event": "heist_the_night", "in_days": 1},
        },
        {
            "label": "Skip the planning",
            "description": "Gary says the best robberies are 'mostly about feeling good'.",
            "critical_success": "You spend the day in the pub feeling great about it. Somehow, you've never been more ready.",
            "success": "You decide you'll make it up as you go. A calm settles over you. Saturday can't come soon enough.",
            "mild_success": "You don't plan, but you do buy a balaclava. That's sort of planning.",
            "mild_failure": "You don't plan, then lie awake all night picturing tent pegs. Saturday comes anyway.",
            "failure": "Not planning makes you so nervous you walk past the marquee nine times. Mr Throgmorton has noticed you.",
            "critical_failure": "You 'accidentally' wander into the marquee in your balaclava, at noon. Mr Throgmorton blows his whistle. You run.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_the_night", "in_days": 1},
            "failure_followup": {"event": "heist_the_night", "in_days": 1},
        },
        {
            "label": "Go in costume",
            "description": "The society's cupboard is very deep.",
            "conditions": {
                "happened": [
                    {
                        "event": "play_costume_cupboard",
                        "option": "go_all_the_way_in",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Mr Throgmorton thinks you're an important visitor and walks you round the trophy cabinet himself. You have the plans.",
            "success": "Nobody looks twice at a person in a frock coat at a vegetable show. You have the plans.",
            "mild_success": "The coat itches, but you learn where everything is in the tent. You have the plans.",
            "mild_failure": "Someone asks you to open the show, and you flee.",
            "failure": "You're recognised by the whole local theatre group, loudly.",
            "critical_failure": "Your sleeve catches a tent rope and takes down the vegetable tent, with you in old-fashioned clothes.",
            "checks": {"social": 1},
            "sets": {"flags": ["heist_blueprints"]},
            "failure_sets": {"flags": ["heist_suspected"]},
            "followup": {"event": "heist_the_night", "in_days": 1},
            "failure_followup": {"event": "heist_the_night", "in_days": 1},
            "effects": {"happiness": "+S"},
        },
    ],
}
