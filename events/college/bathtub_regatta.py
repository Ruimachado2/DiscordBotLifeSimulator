# The Charity Bathtub Regatta

EVENT = {
    "id": "college_bathtub_regatta",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Charity Bathtub Race",
    "description": (
        "It's charity week, and the big event is the bathtub race: teams race old bathtubs down the river to raise money. The race ends just before the weir (a small dam with a drop). Just before.\n\nYour team's bathtub is pink, has a duck painted on the side, and still has the plug chain on it."
    ),
    "options": [
        {
            "label": "Paddle to win",
            "key": "paddle_for_glory",
            "description": "Win it for charity. And for the duck.",
            "critical_success": "You win by a mile, raise a fortune for charity, and the local paper calls you 'Admiral of the Tub'.",
            "success": "First across the line! A big cheque for charity and a medal shaped like a tap.",
            "mild_success": "Fourth place, but you raise a decent amount and only take on a little water.",
            "mild_failure": "Your tub spins in circles for an hour. The crowd starts to chant 'plug, plug, plug'.",
            "failure": "Your tub sinks halfway. You swim the rest, dragging it behind you.",
            "critical_failure": "You miss the finish line. You do not miss the weir.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Sailed a bathtub over a weir for charity",
        },
        {
            "label": "Dress up and wave",
            "description": "It's for charity. Costumes win points too.",
            "critical_success": "Your costume (a giant bar of soap) wins Best in Show and raises more money than the winners.",
            "success": "The crowd loves your costume. Lots of money in the bucket.",
            "mild_success": "Your costume gets a few laughs, and gets soaked.",
            "mild_failure": "The soap costume melts away. Really. You finish the race in a towel.",
            "failure": "Your costume is so big the tub tips over at the start.",
            "critical_failure": "You're dressed as a duck and a real swan takes it very personally.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "Nan's knitted costume is the hit of the regatta. The bucket fills up with money.",
                    "failure": "It turns out that wool soaks up most of a river. The tub tips over at the start.",
                },
            ],
        },
        {
            "label": "Sponsor a team instead",
            "description": "Your money can do the paddling.",
            "critical_success": "Your team wins, your name is on the trophy, and you didn't even get wet.",
            "success": "A good cause and a nice warm feeling. Your team comes a respectable third.",
            "mild_success": "Your team finishes. Eventually. It's the thought that counts.",
            "mild_failure": "Your team's tub is found three days later in a field.",
            "failure": "The team you sponsored spent the money on fancy dress and sank in the first minute.",
            "critical_failure": "The team you sponsored turns out to be a single goose in a sink.",
            "checks": {"money": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Run the cake stall on the bank",
            "description": "Dry land. Lemon drizzle.",
            "critical_success": "Your cakes sell out in ten minutes. You raise more than every tub combined.",
            "success": "A lovely afternoon of cake and cheering. A good amount for charity.",
            "mild_success": "You sell plenty, though a lot of the cake is eaten by you.",
            "mild_failure": "A capsized tub splashes your whole stall. Soggy sponges all round.",
            "failure": "The ducks attack the stall while you're watching the race.",
            "critical_failure": "A runaway bathtub crashes through the river bank and your stall. Lemon drizzle cake everywhere, for miles.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_bake_sale_flapjacks",
                                "option": "make_flapjacks",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You bring the flapjacks that sold out at the school bake sale. They sell out again before the first tub sinks.",
                    "mild_success": "The old flapjack recipe holds up. Mostly.",
                    "failure": "The ducks have clearly heard about your flapjacks. They arrive in neat lines.",
                }
            ],
        },
        {
            "label": "Steer it like you passed your test",
            "description": "Mirror, signal, paddle.",
            "conditions": {"experiences": ["driving"]},
            "critical_success": "You steer the best route, use your indicator and win by a long way. The local paper says you were born to do it.",
            "success": "Smooth steering, no weir, first tub home.",
            "mild_success": "You stall, somehow, but finish second.",
            "mild_failure": "You look for the handbrake at the crucial moment.",
            "failure": "You reverse into the umpire.",
            "critical_failure": "Whoever taught you to drive never taught you about weirs. Over you go.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
        },
    ],
}
