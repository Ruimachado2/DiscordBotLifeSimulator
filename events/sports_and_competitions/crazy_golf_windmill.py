# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_golf_rematch [sports_and_competitions/golf_rematch.py]: time_the_windmill_perfectly, hit_it_as_hard_as_you_can on a win (in 7 to 18 days)
# --- End of story links ---

# Crazy Golf at the Windmill

EVENT = {
    "id": "sport_crazy_golf_windmill",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Windmill on Hole Eighteen",
    "description": (
        "The seafront crazy golf is at the last hole. You are one shot behind a ten-year-old who has been looking very pleased with themselves since hole four.\n\nThe windmill on the eighteenth has been broken for years and goes round whenever it likes. A small crowd has gathered."
    ),
    "options": [
        {
            "label": "Time the windmill perfectly",
            "description": "Watch the sails. Wait. Hit.",
            "critical_success": "The ball slips between the sails, rolls through the windmill and drops into the cup. You win, and the ten-year-old shakes your hand.",
            "success": "A perfect shot. You catch up and then win the extra round.",
            "mild_success": "The ball clips a sail but still gets there. A narrow win, or a respectable draw.",
            "mild_failure": "The sail hits the ball back to your feet. You try again, a bit shaken.",
            "failure": "The ball rolls through, comes out the other side and into the pond.",
            "critical_failure": "The sail launches the ball over the fence and into a passing ice-cream van. The driver lets you keep the ball but not the ice cream.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hit it as hard as you can",
            "description": "Windmills can be pushed around.",
            "critical_success": "The ball goes through the windmill, hits the back and bounces in. You are the Crazy Golf King of the seafront.",
            "success": "A mighty shot that works, although it really should not. The crowd cheers.",
            "mild_success": "It goes in off the wall, with a wobble. A lucky draw.",
            "mild_failure": "The ball hits the windmill and flies back at your knee.",
            "failure": "The ball bounces off the windmill, over the fence and into the beach hut owner's flowerbed.",
            "critical_failure": "The ball goes through the windmill's front and the whole sail comes down on top of you. The ten-year-old checks the rules and claims the hole.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 15, "social": "-XS"},
            "deadly": "Flattened by a falling windmill sail on the eighteenth hole",
        },
        {
            "label": "Talk the child into a draw",
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "You've negotiated bedtime with {child}. A ten-year-old is easy. A draw is agreed, with no choc ices at all.",
                    "mild_success": "You use your {child} voice. It works, at the cost of one choc ice.",
                    "failure": "{child} takes the other child's side, loudly, in front of the whole crowd.",
                }
            ],
            "description": "Diplomacy. Possibly bribery.",
            "critical_success": "The child agrees to a draw and tells everyone you were the better sportsman. You share a lolly.",
            "success": "A draw is agreed. You both walk off feeling like champions.",
            "mild_success": "The child agrees if you buy a choc ice. Worth it.",
            "mild_failure": "The child asks for two choc ices. You pay up.",
            "failure": "The child laughs at you in front of the crowd. Their dad laughs too.",
            "critical_failure": "The child records you offering a bribe and shows their teacher. Somehow it gets back to you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S", "money": "-XS"},
        },
        {
            "label": "Give up politely",
            "key": "concede_gracefully",
            "description": "Some wins are not worth the effort.",
            "critical_success": "The crowd gives you a standing ovation. The child cries and gives you a sticker.",
            "success": "You shake hands. The sea air tastes lovely.",
            "mild_success": "You lose, but the chips afterwards are excellent.",
            "mild_failure": "You lose, and the child asks if you want to practise.",
            "failure": "You lose to a ten-year-old and the whole beach knows by teatime.",
            "critical_failure": "You lose and the child does a victory dance on the green. A seagull steals your chips.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Ask Wilf to caddie",
            "description": "He's seven, but he knows his way round a drawbridge.",
            "conditions": {
                "happened": [
                    {
                        "event": "job_sandcastle_surveyor",
                        "option": "help_him_build_a_better_one",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "Wilf says nobody could live in the windmill, and climbs on it. You are both asked to leave.",
            "failure": "Wilf measures the wind with a wet finger for so long that you run out of time.",
            "mild_failure": "Wilf's advice is 'dig a moat'. It does not help.",
            "mild_success": "Wilf counts the sails aloud and you sneak through on 'now-ish'.",
            "success": "'Now,' says your old commanding officer, who knows about structures. It goes straight through.",
            "critical_success": "Wilf tells you exactly when to hit, to the second. Hole in one. The smug ten-year-old salutes him.",
        },
    ],
}
