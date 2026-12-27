# Mrs Crumb turns up with your order on a day you need it.

EVENT = {
    "id": "cast_cook_rough_day",
    "title": "Hot Dinner, No Questions",
    "conditions": {"cast": {"cook": {"min": 2}}},
    "description": "It's been one of those days. There's a knock, and there stands {cook} in her tabard with a covered plate. 'You looked like you needed your usual,' she says. She can't possibly have seen you.",
    "options": [
        {
            "label": "Tuck in",
            "description": "Before it goes cold.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_school_seconds",
                                "outcome": "win",
                                "option": "let_someone_else_have_it",
                            },
                        ],
                    },
                    "success": "Pudding is crumble, the whole dish. 'You gave yours away once,' says {cook}. 'This is that one, with interest.'",
                    "failure": "You burn your mouth on the crumble you once gave away. It has stayed very hot.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "cast_cook_she_knows", "option": "own_up", "outcome": "win"}
                        ]
                    },
                    "success": "It's exactly as you like it, made with butter. She watches to see that you notice.",
                    "failure": "You burn your mouth and ask what's in it. 'Butter,' she says, with meaning.",
                },
            ],
            "critical_success": "Every mouthful puts something right. By pudding you can't remember what was wrong.",
            "success": "It's exactly as you like it. You feel human again, or near enough.",
            "mild_success": "It helps. Not everything, but it helps.",
            "mild_failure": "You pick at it. {cook} takes it away half full, looking worried and a bit put out.",
            "failure": "You burn your mouth on the first bite and say a word {cook} doesn't care for.",
            "critical_failure": "The plate slides off your lap. {cook} looks at it on the floor for a very long time.",
            "checks": {"happiness": 1},
            "effects": {"health": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"cook": "+1"}, "gloom": "-2"},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Ask her to stay",
            "description": "There's a spare chair.",
            "critical_success": "She stays all evening, hairnet on, and listens to every word. It's the best you've felt in ages.",
            "success": "{cook} sits and has a brew while you talk. She's a good listener.",
            "mild_success": "She stays ten minutes. It's a nice ten minutes.",
            "mild_failure": "{cook} has sittings to get to. You ask twice, which is once too many.",
            "failure": "You moan so long that her custard sets solid. She's not impressed.",
            "critical_failure": "You criticise the gravy while unburdening yourself. {cook} leaves with the plate, her nose in the air.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"cook": "+1"}, "gloom": "-2"},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Cook for her instead",
            "description": "When did anyone last feed her?",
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
                    "success": "You make her own crumble. She eats it in silence, then says, 'Somebody listened,' and gives you nine out of ten.",
                    "failure": "You attempt her own crumble. She can tell exactly which line of the napkin you skipped.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_she_knows",
                                "option": "bake_one_with_butter_right_now",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "She remembers your emergency crumble and expects great things. She gets them.",
                    "failure": "'And you did so well with that crumble,' she says, poking the raw middle.",
                },
            ],
            "critical_success": "{cook} takes one bite, goes very quiet and says nobody has cooked for her in years. She asks for the recipe.",
            "success": "She clears the plate and gives you eight out of ten, which from her is a knighthood.",
            "mild_success": "She eats most of it, bravely.",
            "mild_failure": "She asks, kindly but firmly, what it's meant to be.",
            "failure": "It's raw in the middle. {cook} gives you a talk on food hygiene.",
            "critical_failure": "The pan catches fire. {cook} puts it out with her tabard and sends you the bill for a new one.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"cook": "+2"}},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Thank her and save it",
            "description": "You're not hungry yet.",
            "critical_success": "It's still piping hot at midnight, and even better. {cook} never wants the plate back.",
            "success": "You have it later and it cheers you up no end.",
            "mild_success": "It reheats reasonably well.",
            "mild_failure": "You forget it overnight. {cook} somehow knows.",
            "failure": "You find it days later, furry. {cook} is at the door asking for her plate.",
            "critical_failure": "You break the plate. It was her best one, and she makes sure you know it.",
            "checks": {"stress": -1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
    ],
}
