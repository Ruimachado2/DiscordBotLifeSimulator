# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_twilight_jumble_sale [twilight/after_twilight_jumble_sale.py]: buy_it_all_back on a loss (in 2 to 8 days)
#   after_twilight_jumble_sale_well [twilight/after_twilight_jumble_sale_well.py]: buy_it_all_back on a win (in 2 to 8 days)
# --- End of story links ---

# The Jumble Sale

EVENT = {
    "id": "twilight_jumble_sale",
    "stages": ["senior"],
    "title": "Your Own Things at the Jumble Sale",
    "description": (
        "The church hall jumble sale is very busy. You are looking at the second-hand books when you notice a table of familiar things: your teapot, your slippers and a framed photo of your younger self.\n\nSomeone has been very helpful with clearing out your house."
    ),
    "options": [
        {
            "label": "Buy it all back",
            "description": "At jumble sale prices.",
            "critical_success": "You buy everything for two pounds, and the stallholder throws in a cake. The teapot, in fact, was worth more than that.",
            "success": "A fair price for your own things. You carry it all home in a shopping trolley.",
            "mild_success": "You buy the teapot and the picture, and leave the slippers.",
            "mild_failure": "The prices have gone up since you arrived. You buy the picture only.",
            "failure": "Another bidder buys the teapot first. You are very upset.",
            "critical_failure": "The picture is sold to a man who says it matches his sofa. He will not discuss it.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_memoir"]},
                    "success": "The seller recognises you from your book and knocks the price down. You carry it all home, having signed a slipper.",
                    "critical_success": "A reader of your memoir buys it all back for you, on condition you tell them the bit you left out of chapter six.",
                    "failure": "A fan of your memoir outbids you for the teapot, because it's 'THE teapot, from chapter two'.",
                },
            ],
            "checks": {"money": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Find out who donated them",
            "description": "A quiet word with the organiser.",
            "critical_success": "It was a well-meaning neighbour, who apologises. You are handed back everything, and a hug.",
            "success": "Someone you know admits it was them. It is an awkward chat, but the things come home.",
            "mild_success": "You get half the story and half the things back.",
            "mild_failure": "The organiser does not know. A very long conversation about the tombola follows.",
            "failure": "The organiser says it was you who donated them. You do not remember that at all.",
            "critical_failure": "The organiser shows you a signed form. It is your own signature, and it is very sloppy.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "It turns out the house was cleared that time you were officially dead. The vicar apologises and hands everything back.",
                    "mild_success": "The organiser shows you the form: 'Belongings of the dead person'. You get half of them back once you prove you're alive.",
                    "mild_failure": "The form says you're deceased, and nobody will give a dead person a teapot.",
                    "failure": "The organiser says it was left over from when you were dead, and the sale is final.",
                },
            ],
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Let it go and buy a cake",
            "description": "Things are only things.",
            "critical_success": "The cake is excellent, the sun is out, and you feel light as a feather. You win a raffle prize on the way out.",
            "success": "You enjoy a slice of Victoria sponge, and let the past be. It is quite freeing.",
            "mild_success": "The cake is a little dry, but the company is lovely.",
            "mild_failure": "The cake is gone, and so is the tea. Only the jumble is left.",
            "failure": "You buy a cake and see your slippers on a stranger. It is very sad.",
            "critical_failure": "You see your teapot being bought by someone you dislike. You go home and eat the cake alone.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Pretend they are nothing to do with you",
            "description": "A very quiet browse.",
            "critical_success": "Nobody notices you at all. You end up with a rare book and a free coffee.",
            "success": "You walk straight past, and nobody notices.",
            "mild_success": "You browse the books in peace, but your eyes keep drifting to the teapot.",
            "mild_failure": "A neighbour says 'Isn't that your teapot?' loudly.",
            "failure": "A neighbour says 'Isn't that your teapot?' even more loudly.",
            "critical_failure": "The whole hall learns it is your teapot. You are given a round of applause out of pity.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "twilight_the_will",
                                "option": "spend_it_all_first",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You did say you'd spend it all first. You walk past without looking back and let the teapot go to a good home.",
                    "failure": "'Isn't that your teapot?' says a neighbour. 'Selling everything, are we, after all that spending?' The whole hall turns.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
