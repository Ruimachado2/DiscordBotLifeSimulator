# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_rival_bake_off [cast/after_cast_rival_bake_off.py]: judge_it_instead on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The rival enters the same competition as you.

EVENT = {
    "id": "cast_rival_bake_off",
    "faction": "neighbours",
    "title": "The Street Bake-Off",
    "description": (
        "The street is holding a bake-off, and of course {rival} has entered. They "
        "have arrived with a three-tier cake shaped like a swan.\n\n"
        "It is wearing a tiny crown. You have a packet of biscuits and a dream."
    ),
    "conditions": {"cast": {"rival": "met"}},
    "weight": 2,
    "options": [
        {
            "label": "Bake something enormous",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["master_baker"],
                        "cast": {
                            "rival": "met",
                        },
                    },
                    "success": "You are a master baker. The result is obscene. {rival} looks from your cake to their swan and quietly takes the swan home.",
                    "failure": "Even a master baker can be too ambitious. It topples, and {rival} dines out on it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_borrowing",
                                "outcome": "win",
                                "option": "offer_to_help_bake_it",
                            },
                        ],
                    },
                    "success": "You learnt from the woman with the nine-foot sponge. Yours wins, and {rival} congratulates you through gritted teeth.",
                    "failure": "It collapses in judging, just like that sponge at number 14 nearly did. {rival} wins.",
                },
            ],
            "description": "Go big or go home.",
            "critical_success": "Your five-tier castle cake has a working drawbridge. The judges weep. {rival} stares at it for a long time, then claps, slowly.",
            "success": "Your giant cake wins. {rival} congratulates you through gritted teeth and swears revenge next year.",
            "mild_success": "Your cake comes second, one place above {rival}'s swan. You'll take it. They won't.",
            "mild_failure": "Your cake leans, then leans more. You come behind {rival}, who sends you a kind note. It's not kind.",
            "failure": "Your cake collapses during judging. {rival} wins and dedicates the trophy to 'those who tried'.",
            "critical_failure": "Your cake collapses onto the judges. {rival} wins, and someone has to go to A&E with icing in their ear.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Sabotage the swan",
            "conduct": "shifty",
            "description": "A small nudge. Nobody would know.",
            "critical_success": "The swan's crown slips at the perfect moment and the whole thing honks over. Nobody saw you. You win with your biscuits.",
            "success": "A carefully placed sneeze sends the swan's head flying. {rival} is furious. You win by default, very quietly.",
            "mild_success": "The swan droops a little. {rival} comes second and gives everyone suspicious looks, mostly you.",
            "mild_failure": "You knock the swan, but {rival} catches it. They know. They don't say anything. They just know.",
            "failure": "You are caught with your hand in the swan. {rival} wins anyway and tells the local paper.",
            "critical_failure": "You are caught, live-streamed and disqualified, and the swan turns out to have been insured.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-2"}},
        },
        {
            "label": "Offer to team up",
            "description": "Two bakers, one cake, no losers.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_school_seconds",
                                "outcome": "win",
                                "option": "ask_for_the_recipe",
                            },
                        ],
                    },
                    "success": "You bring Mrs Crumb's crumble and {rival} brings the swan. Together it wins, and it's almost nice.",
                },
            ],
            "critical_success": "You and {rival} bake together and win, and somewhere between the sponge and the icing, you become friends. Sort of.",
            "success": "{rival} agrees, surprised. Your joint cake wins. You both pose with the trophy and it's almost nice.",
            "mild_success": "{rival} agrees, but you argue about the icing all afternoon. You come third, together.",
            "mild_failure": "{rival} says no, laughing a little too long. You bake alone and come last.",
            "failure": "{rival} agrees, then takes all the credit when it wins. Your name isn't even on the card.",
            "critical_failure": "{rival} agrees, then 'accidentally' adds salt instead of sugar to your half. The judges are sick.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Judge it instead",
            "description": "The real power is the clipboard.",
            "critical_success": "You judge so fairly and so wisely that even {rival} respects it. They come second and thank you. Strange times.",
            "success": "You get to taste every cake. You give {rival}'s swan a fair score and only roll your eyes a little.",
            "mild_success": "Judging is lovely, apart from {rival} watching you taste their cake like a hawk.",
            "mild_failure": "You mark {rival} down and everyone thinks it's personal. It is, a bit.",
            "failure": "You eat so much cake you have to lie down in the gazebo. {rival} wins and makes a speech about 'professionalism'.",
            "critical_failure": "You eat too much cake and are sick behind the gazebo, in front of {rival}'s mum.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
