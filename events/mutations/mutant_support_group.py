# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mutation_five_a_side_final [mutations/five_a_side_cup.py]: start_a_mutant_five_a_side_team on a win (in 6 to 14 days), if its conditions hold
# --- End of story links ---

# For any character with at least one mutation.

EVENT = {
    "id": "mutation_support_group",
    "title": "Mutants Anonymous",
    "description": (
        "There's a support group for people with new mutations in the church hall on Thursdays. There are biscuits, a man with antlers runs it, and the woman in charge of the big tea pot can boil it with her eyes.\n\nTonight it's your turn to stand up and talk."
    ),
    "conditions": {"mutations": {"min": 1}},
    "weight": 2,
    "options": [
        {
            "label": "Share your feelings honestly",
            "description": "'Hello. My name is {name}, and I'm a bit different.'",
            "critical_success": "You speak from the heart. The man with antlers cries. Everyone hugs you, carefully. You go home feeling truly understood for the first time in ages.",
            "success": "You talk, they listen, and somebody says 'same' at exactly the right moment. It helps more than you thought it would.",
            "mild_success": "It's a bit awkward, but a woman with scales gives you her number and says to ring her any time.",
            "mild_failure": "You get nervous and talk about the bus for ten minutes. Everyone nods politely.",
            "failure": "You tell them far too much. Even the man with antlers looks uncomfortable, and he's seen everything.",
            "critical_failure": "You cry so hard that the urn lady has to take you outside. She boils the kettle at you, kindly, but it's very hot.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-2"},
            "text_variants": [
                {
                    "conditions": {"flags": ["spider_powers"]},
                    "success": "You tell them about the ceiling. The man with antlers says 'same' and means it. It helps more than you thought.",
                    "failure": "You web the biscuit tin without thinking while you talk. Even the man with antlers looks uncomfortable.",
                },
                {
                    "conditions": {"flags": ["depressed"]},
                    "success": "You say out loud how low you've been. Nobody hurries you, and somebody refills your cup.",
                    "mild_failure": "It comes out all wrong and mostly about biscuits, but the man with antlers checks on you after.",
                },
            ],
        },
        {
            "label": "Show off what you can do",
            "description": "These people won't judge. Probably.",
            "critical_success": "Your demonstration brings the house down. The group votes you Mutant of the Month and gives you a mug that says so.",
            "success": "Everyone is impressed. A shy lad with a tail says you've inspired him to stop hiding it.",
            "mild_success": "It goes well, but someone else does something better straight afterwards. Show-off.",
            "mild_failure": "You're a bit rusty and it goes wrong in front of the whole hall. The man with antlers says 'that's what we're here for'.",
            "failure": "Your demonstration knocks over the urn. The urn lady takes this personally.",
            "critical_failure": "You set off the church fire alarm. The vicar comes in, sees everyone, and quietly goes back out again.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_gills"]},
                    "success": "You put your whole head in the urn's washing-up bowl and chat from the bottom. A shy lad with a tail says you've inspired him.",
                    "failure": "You demonstrate the gills, splash the urn and the urn lady takes it personally.",
                },
                {
                    "conditions": {"mutations": {"min": 2}},
                    "success": "You demonstrate more than one mutation. There's a gasp, and the man with antlers asks you to do Thursdays.",
                    "failure": "Your mutations set each other off and the urn goes over. The urn lady takes this personally.",
                },
            ],
        },
        {
            "label": "Just eat the biscuits and listen",
            "description": "The custard creams are really good here.",
            "critical_success": "You hear a story so lovely and so strange that it changes how you see your own mutation. Also, you find a hidden packet of chocolate digestives.",
            "success": "You sit, you listen, you eat six biscuits. Other people's problems make yours feel smaller.",
            "mild_success": "It's nice. A bit long. The biscuits run out at the halfway point.",
            "mild_failure": "The group notices you haven't said anything and they all turn to look at you at once.",
            "failure": "You eat the last custard cream. There's a rule about the last custard cream. Nobody told you the rule.",
            "critical_failure": "You choke on a biscuit. A woman with four arms squeezes your tummy to get it out, from every direction at once.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Start a mutant football team",
            "key": "start_a_mutant_five_a_side_team",
            "description": "With this lot, you'd be unbeatable.",
            "critical_success": "The team is unstoppable. Gills in goal, extra arms in defence. You win the local league and the trophy is on the church hall windowsill for years.",
            "success": "The first training session is chaos, but brilliant chaos. You've got a team, and you've got friends.",
            "mild_success": "Five people sign up. Two of them are the same person with two heads. It counts.",
            "mild_failure": "Nobody can agree what counts as touching the ball by hand when someone has three hands.",
            "failure": "The league bans the team before the first match. The appeal letter has three different kinds of handwriting on it.",
            "critical_failure": "The first match ends in a brawl, a glowing goalkeeper and a very long letter from the council.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
