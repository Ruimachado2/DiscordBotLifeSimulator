# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_barrys_sphinx [money_madness/barrys_sphinx.py]: invest_your_savings (in 8 to 16 days); offer_to_be_the_tour_guide, help_lay_the_capstone on a win (in 8 to 16 days)
# --- End of story links ---

# An Actual Pyramid Scheme

EVENT = {
    "id": "money_actual_pyramid_scheme",
    "stages": ["young_adult", "adult"],
    "title": "An Actual Pyramid Scheme",
    "description": (
        "Your uncle Barry rings with an investment opportunity. It's a pyramid scheme. Not the bad kind: he's really building a pyramid in the field behind the garden centre, and he wants you to join right from the start.\n\nHe promises 'massive returns' and has bought two thousand breeze blocks on credit."
    ),
    "options": [
        {
            "label": "Invest your savings",
            "description": "Barry's never been wrong. Except all those times.",
            "critical_success": "The pyramid becomes a tourist attraction overnight. Coach trips arrive from every county. You and Barry are rich.",
            "success": "Barry's pyramid draws a crowd and sells ice creams. Your investment pays back with interest.",
            "mild_success": "It's more of a triangle than a pyramid, but people pay to see it. You make a bit back.",
            "mild_failure": "The council says it's a 'shed without planning permission'. Barry gets fined. You lose a little.",
            "failure": "The pyramid collapses in the first light breeze. Barry blames the blocks. The blocks blame Barry.",
            "critical_failure": "Barry's pyramid is declared a sacred site by a group of very persistent druids. They chain themselves to it and to you.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "-M", "happiness": "+M"},
            "critical_success_effects": {"money": "+XL"},
            "failure_effects": {"stress": 20},
            "money_gained": {"mild_success": "+S", "success": "+L"},
        },
        {
            "label": "Politely decline",
            "description": "'Not this time, Barry.'",
            "critical_success": "Barry respects your decision so much he gives you a free pyramid-shaped teapot. It's actually lovely.",
            "success": "Barry takes it well. You feel lovely, as if you have just escaped something.",
            "mild_success": "Barry's a bit hurt, but he gets over it by phoning your cousin.",
            "mild_failure": "Barry takes it personally. He leaves a breeze block on your doorstep every week, as a reminder.",
            "failure": "Barry tells the whole family you 'lack vision'. Christmas will be awkward.",
            "critical_failure": "Barry signs you up anyway. You're now legally a partner in Barry's Pyramids Ltd.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Offer to be the tour guide",
            "description": "No money down. Just your charm.",
            "critical_success": "Your tours are a smash hit. You make up legends about Pharaoh Barry the First and people pay double.",
            "success": "You lead tours around the pyramid in a tea towel headdress. Tips pour in.",
            "mild_success": "A few people come. One tips you a toffee. It's a start.",
            "mild_failure": "Your tour group asks hard questions about ancient history. You say 'Barry' a lot.",
            "failure": "Your only tour group gets lost inside the pyramid, which is about the size of a garage.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "You claim the pyramid has a curse to spice up the tour. Then it actually does.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+S", "social": "+M"},
        },
        {
            "label": "Help put on the top stone",
            "key": "help_lay_the_capstone",
            "description": "Barry needs someone to climb up there.",
            "critical_success": "You place the golden top stone at sunset. It's magnificent. Barry gives you half the company.",
            "success": "You climb up and fit the top stone perfectly. The crowd below cheers. Barry pays you handsomely.",
            "mild_success": "The top stone goes on, wonky. It's fine. Barry calls it 'artistic'.",
            "mild_failure": "The top stone slips. You both watch it roll into the garden centre's pond.",
            "failure": "The top layer gives way and you slide down the side of the pyramid on your bottom, one block at a time.",
            "critical_failure": "It turns out it was a pyramid scheme after all, and you were right at the top when it collapsed.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Fell victim to a money scam shaped like a pyramid, literally",
        },
    ],
}
