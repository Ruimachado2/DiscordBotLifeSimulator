# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_cake_rota [food_disasters/after_food_cake_rota.py]: buy_one_and_decant_it on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Cake Rota

EVENT = {
    "id": "food_cake_rota",
    "conditions": {"flags": ["has_job"]},
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Cake Rota",
    "description": (
        "Your turn to bring in cake for the office has come around, and it has been noted in writing. "
        "Last week Denise brought in a lemon drizzle with a hand-piped slogan. The week before, Alan made a croquembouche.\n\n"
        "A supermarket sponge will be seen as an act of war."
    ),
    "options": [
        {
            "label": "Bake something ambitious",
            "description": "Make it better than theirs.",
            "critical_success": "Your amazing three-level chocolate cake gets a round of applause. Someone suggests you should go on television and you like the idea a little.",
            "success": "The cake is a hit. Denise asks for the recipe in a tone that suggests she'll be offering a trade.",
            "mild_success": "It leans to one side but tastes delicious. People are kind about the lean and eat every crumb.",
            "mild_failure": "The middle is a bit raw. People politely eat only around the edges.",
            "failure": "The cake collapses in the lift. You serve it with spoons and say it is a trifle. Nobody is fooled.",
            "critical_failure": "You drop the whole thing in the car park. A seagull eats it in front of everyone and the rota is revised to exclude you.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "You are a master baker and Denise knows it. The cake is a hit and the rota quietly moves your name to 'guest'.",
                    "critical_success": "Your cake has tiers. Alan takes one look at his croquembouche photos and deletes them.",
                    "failure": "Even a master baker can't beat the office lift. You serve it with spoons and say it is a trifle.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_elders_indoors",
                                "option": "bake_them_something",
                                "outcome": "critical_success",
                            }
                        ]
                    },
                    "success": "You make the shortbread the Folding Chair Elders wrote into their minutes. Denise eats one in silence and withdraws from the contest.",
                    "failure": "You make the shortbread the Elders praised. The office is not the Elders. It's gone by ten and nobody takes minutes.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_the_napkin",
                                "option": "follow_it_to_the_letter",
                                "outcome": "win",
                            }
                        ],
                        "cast": {"cook": "met"},
                    },
                    "success": "{cook}'s crumble again, butter and all. Alan asks who taught you and you just tap your nose.",
                    "failure": "You try {cook}'s crumble in an office tin. It doesn't travel. It arrives as two separate layers and a lot of explaining.",
                },
            ],
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"social": "+M", "stress": "+S", "money": "-XS"},
            "critical_failure_effects": {"social": -25, "happiness": -20},
        },
        {
            "label": "Buy one and pretend",
            "key": "buy_one_and_decant_it",
            "description": "Put it on a nice plate and say it's yours. Nobody will know.",
            "critical_success": "The plate does the trick. Denise says it is 'very rustic' and nobody ever suspects a thing.",
            "success": "Nobody suspects you and the cake is praised. You nod humbly and take the praise for a bakery's work.",
            "mild_success": "You get away with it, except someone mutters that it tastes 'a bit professional'. You say you are very good.",
            "mild_failure": "You leave the price sticker on the bottom. Alan finds it and says nothing, quite loudly.",
            "failure": "The bakery box is in the recycling bin by the kettle. The whole office saw it.",
            "critical_failure": "The shop's cardboard cake board slips out when you cut it. Someone reads the shop's name aloud, slowly and with joy.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS", "money": "-S"},
        },
        {
            "label": "Swap with someone",
            "description": "Do a deal. Do their bin job.",
            "critical_success": "Alan agrees to do your turn for a month in exchange for one Friday of bin duty. Everyone gets a better deal than they deserve.",
            "success": "You trade your cake turn for a stapler hunt and everyone is happy. Nobody asks what happened to the stapler.",
            "mild_success": "You find someone willing to swap, but they ask for a favour later. You write it on the back of your hand.",
            "mild_failure": "The swap goes ahead, but they bring in a very good cake and you are now behind on the rota and in debt.",
            "failure": "Your deal is overheard and the rota is formally revised. Everyone's turn comes round faster.",
            "critical_failure": "Your swap partner takes the deal, forgets, brings no cake, and you are blamed in the minutes.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Bring biscuits and a confident smile",
            "description": "It's a kind of cake. Sort of.",
            "critical_success": "You say the word 'biscuits' with such calm that everyone agrees biscuits are the new cake. Denise is quietly impressed.",
            "success": "The biscuits go down fine. A few people nod at the choice. One asks if they are posh.",
            "mild_success": "There are mutters, but the biscuits vanish. A polite comment is made about the rota being 'flexible'.",
            "mild_failure": "Someone says 'oh, biscuits' in the voice of a person at a funeral. They eat three, mind.",
            "failure": "The biscuits are soft because you left the tin open. Nobody says anything for a long time.",
            "critical_failure": "A formal complaint is filed about the biscuits. It is read out at the next meeting with the minutes of the cake rota.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-XS", "happiness": "+XS", "social": "-XS"},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
