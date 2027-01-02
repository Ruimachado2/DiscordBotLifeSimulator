# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_alarm [heist/the_alarm.py]: join_the_search_party_and_grab_the_marrow on a win (next day)
#   heist_the_night [heist/the_night.py]: any option on a win (next day)
# May book:
#   heist_community_service [heist/community_service.py]: any option except put_it_back_with_an_anonymous_note on a loss (in 3 to 8 days), if its conditions hold
#   heist_postcard_from_gary [heist/postcard_from_gary.py]: any option except put_it_back_with_an_anonymous_note on a win (in 6 to 14 days), if its conditions hold
#   heist_throgmorton_thanks [heist/throgmorton_says_thanks.py]: put_it_back_with_an_anonymous_note on a win (in 4 to 10 days)
# --- End of story links ---

# The Heist, the end (after heist_the_night or heist_the_alarm, with the
# marrow in hand). Getting away sets heist_pulled_off and pays out big;
# getting caught sets heist_caught. Either way the chain ends here.

EVENT = {
    "id": "heist_the_getaway",
    "title": "The Getaway",
    "description": (
        "You have the Golden Marrow. It's heavier than it looks, and warm, as if it's proud of you. Behind you, a light comes on in the vicarage. A dog barks. Somebody shouts 'Oi!' in a very official sort of voice.\n\nGary is revving an engine somewhere in the dark. 'GET IN,' he hisses. 'OR DON'T. BUT DECIDE.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Escape on Gary's tractor",
            "description": "Top speed: eleven miles an hour. Downhill.",
            "critical_success": "The tractor roars into the night with the marrow strapped on like a trophy. By morning you've sold it to a man in a hat for a fortune. The heist is legend.",
            "success": "You drive slowly off into the fog, the marrow riding in the front. A buyer is found by breakfast. You pulled it off!",
            "mild_success": "The tractor runs out of diesel a mile out, but you push it home. You sell the marrow for a bit less than hoped. Still: you pulled it off.",
            "mild_failure": "The tractor gets stuck in a hedge. The police find you there at dawn, asleep, cuddling the marrow.",
            "failure": "A pensioner on a mobility scooter overtakes you and blocks the lane. The police arrive. You're caught.",
            "critical_failure": "The tractor reverses into the duck pond with you, Gary and the marrow on it. You're caught, and damp.",
            "checks": {"fitness": 1},
            "effects": {"money": "+XL", "happiness": "+L", "stress": "-M"},
            "critical_success_effects": {"money": 100},
            "failure_effects": {"money": "-M", "stress": 25, "social": "-S"},
            "sets": {
                "flags": [
                    "heist_pulled_off",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
        },
        {
            "label": "Sell it to the mysterious collector",
            "description": "Gary knows a man. The man has a monocle. That's all Gary knows.",
            "critical_success": "The collector pays double, in gold coins, then vanishes in a puff of smoke. You pulled it off, and you have questions.",
            "success": "The man with the monocle hands over a briefcase of cash and tips his hat. You pulled it off!",
            "mild_success": "He haggles hard and pays partly in vouchers, but it's done. You pulled it off.",
            "mild_failure": "The collector peels off his monocle. It's the show secretary in disguise. You're caught.",
            "failure": "The collector is an undercover officer. The monocle should have warned you. You're caught.",
            "critical_failure": "The collector is the judge's wife, and she has brought the whole Women's Institute. You're caught, and lectured.",
            "checks": {"social": 1},
            "effects": {"money": "+XL", "happiness": "+L", "stress": "-M"},
            "critical_success_effects": {"money": 100},
            "failure_effects": {"money": "-M", "stress": 25, "social": "-S"},
            "sets": {
                "flags": [
                    "heist_pulled_off",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
        },
        {
            "label": "Smuggle it out in Mavis's handbag",
            "description": "Nobody, not even the police, searches a pensioner's handbag.",
            "critical_success": "Mavis walks the marrow straight past three policemen, who help her across the road. It sells for a fortune. You pulled it off.",
            "success": "The marrow fits perfectly between her mints and her tissues. It's sold by teatime. You pulled it off!",
            "mild_success": "The handbag strap snaps at the last corner, but Mavis acts as if nothing's wrong. It's sold. You pulled it off.",
            "mild_failure": "Mavis gets stopped for a random handbag check. It's the first one in village history. You're caught.",
            "failure": "Mavis forgets which handbag it's in and hands the wrong one to the police. It's the marrow one. You're caught.",
            "critical_failure": "Mavis confesses everything the moment a policeman says 'evening'. She also confesses to 1974. You're caught.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "conditions": {"flags": ["heist_safecracker"]},
            "effects": {"money": "+XL", "happiness": "+L", "stress": "-M"},
            "critical_success_effects": {"money": 100},
            "failure_effects": {"money": "-M", "stress": "+L", "social": "-S"},
            "sets": {
                "flags": [
                    "heist_pulled_off",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
        },
        {
            "label": "Take the biggest share",
            "key": "take_the_lion_s_share",
            "conduct": "selfish",
            "description": "You did negotiate the bigger cut. Time to collect it, and run.",
            "critical_success": "You sell the marrow, pay Gary with nothing but kind words and keep a huge amount of money. You pulled it off, and Gary still thinks you're his best mate.",
            "success": "You sell the marrow and pocket the big cut, as agreed. Gary grumbles. You pulled it off!",
            "mild_success": "You get the big cut, minus Gary's 'expenses' (a lot of babyccinos). Still: you pulled it off.",
            "mild_failure": "Gary feels cheated and tells the police about you, just to get back at you. You're caught.",
            "failure": "You spend so long counting your share that the police arrive. You're caught.",
            "critical_failure": "Gary, Gary's mum and the police all arrive at once to claim their cut. You're caught, by all of them.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "conditions": {"flags": ["heist_big_cut"]},
            "effects": {"money": "+XL", "happiness": "+L", "stress": "-M"},
            "critical_success_effects": {"money": 150},
            "failure_effects": {"money": "-M", "stress": 25, "social": "-S"},
            "sets": {
                "flags": [
                    "heist_pulled_off",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
            "failure_sets": {
                "flags": [
                    "heist_caught",
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
        },
        {
            "label": "Put it back with an anonymous note",
            "description": "'Sorry. It looked lonely.' The thrill was the point, really.",
            "critical_success": "You slip the marrow back with a note. It becomes a village mystery, and the show sells out next year. You feel quietly wonderful.",
            "success": "The marrow is back on its cushion by dawn. Nobody ever knows. Gary says you're too kind, but hugs you.",
            "mild_success": "You put it back, slightly wonky. The committee blames the wind. You're in the clear.",
            "mild_failure": "Mr Throgmorton catches you putting it back. He's so confused he just tells you off and lets you go.",
            "failure": "You're spotted putting it back and get a long telling-off from the parish council. At least you're not arrested.",
            "critical_failure": "You put it back in the wrong cabinet and the vicar finds it in the jam. The whole village gives you funny looks.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "standing": {"failure": {"council": "-1"}},
            "sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
            "failure_sets": {
                "flags": [
                    "-heist_crew",
                    "-heist_big_cut",
                    "-heist_suspected",
                    "-heist_inside_man",
                    "-heist_safecracker",
                    "-heist_blueprints",
                    "-heist_has_marrow",
                ]
            },
        },
    ],
}
