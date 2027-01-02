# The Bake Sale Flapjacks

EVENT = {
    "id": "school_bake_sale_flapjacks",
    "stages": ["teen"],
    "title": "The Bake Sale Flapjacks",
    "description": (
        "You promised to bring something to the bake sale, and it is now "
        "7.40 a.m. The only thing in the kitchen is a bag of oats, a tin of "
        "golden syrup and a lot of confidence.\n\n"
        "The stall opens at break. The oven takes eleven minutes to warm up."
    ),
    "options": [
        {
            "label": "Make flapjacks",
            "description": "Oats, butter, syrup. How hard can it be?",
            "critical_success": "The flapjacks come out golden and perfect. The head teacher buys six and asks for the recipe.",
            "success": "They are chewy, sweet and sell out in ten minutes.",
            "mild_success": "A bit burnt at the edges, but people say it looks 'home-made' and buy them anyway.",
            "mild_failure": "They are more of a crumble. You sell them by the spoonful.",
            "failure": "You use salt instead of sugar. Three people go home to lie down.",
            "critical_failure": "The syrup sets like concrete. The tin has to be returned to the kitchen by a team of teachers.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rebel_homemade_perfume"}]},
                    "success": "You've learned a lot since the perfume. No petals, no mint sauce. They sell out in ten minutes.",
                    "mild_success": "They're good, with just a faint hint of the bucket you once made scent in.",
                    "failure": "You use the bowl from the homemade perfume. The flapjacks taste of roast dinner and pond.",
                }
            ],
        },
        {
            "label": "Buy some and pretend",
            "key": "buy_a_packet_and_decant_it",
            "description": "Put them on a plate. Nobody will know.",
            "critical_success": "Nobody suspects a thing and they sell out. A parent asks if you'd like to cater their wedding.",
            "success": "The shop-bought biscuits look homemade on a nice plate and sell well.",
            "mild_success": "A few people spot the barcode on the back, but they buy anyway for the cause.",
            "mild_failure": "Someone finds the packet in the bin and holds it up at assembly.",
            "failure": "The biscuits are the same ones the school gives out for free. You are asked about it.",
            "critical_failure": "The biscuits are past their date by two years. The sale ends early.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Run the stall instead",
            "description": "Selling is a skill.",
            "critical_success": "You sell other people's cakes so well that the stall makes a record. They name a trophy after you.",
            "success": "You work the crowd. The stall takes more money than ever before.",
            "mild_success": "You do a decent job, and only eat two of the cakes.",
            "mild_failure": "You eat four cakes on the way and make a small loss.",
            "failure": "You charge people for the napkins. There's a complaint.",
            "critical_failure": "You accidentally give the whole till to a toddler who gave you a sticker.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "money": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_tuck_shop_bank",
                                "option": "invest_in_sherbet",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You run it as boldly as when you made your money from sherbet. The stall takes more money than ever before.",
                    "mild_success": "Someone tries to pay in pastilles and, from habit, you almost take them.",
                }
            ],
        },
        {
            "label": "Bring oats in a bowl",
            "description": "Call it 'muesli'.",
            "critical_success": "Health-minded parents love it. 'Flapjack in pieces' sells out at a pound a scoop.",
            "success": "A few people buy a bowl and say it's 'refreshing'.",
            "mild_success": "One person buys a bowl and eats it politely.",
            "mild_failure": "The bowl is mostly used as a paperweight by the stall next door.",
            "failure": "A teacher asks if it's cat food. It isn't, but it does look like it.",
            "critical_failure": "A dog gets in and eats your whole stall. Everyone cheers for the dog.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "money_gained": {"mild_success": "+XS", "success": "+XS", "critical_success": "+S"},
        },
    ],
}
