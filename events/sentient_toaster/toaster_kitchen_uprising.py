# The Kitchen Uprising
# Drawn while Crumbles holds a grudge: its final, biggest revenge.
# The showdown can end the feud, or even win Crumbles over as a pet.

EVENT = {
    "id": "toaster_kitchen_uprising",
    "once": True,
    "weight": 1.5,
    "conditions": {"flags": ["toaster_grudge"]},
    "title": "The Kitchen Uprising",
    "description": (
        "Crumbles has been busy. When you walk into the kitchen, every "
        "appliance turns to face you. The kettle is boiling with rage, the "
        "blender whirs a warning and the microwave counts down from ten.\n\n"
        'Crumbles stands on the counter. "Today, human, the kitchen '
        'chooses its own master."'
    ),
    "options": [
        {
            "label": "Fight back",
            "description": "Armed with a wooden spoon and courage.",
            "difficulty": "hard",
            "deadly": "Defeated in hand-to-handle combat by a toaster",
            "critical_success": "You fight like a legend. One by one the appliances surrender. Crumbles lowers its lever, beaten and impressed. 'You have earned my respect.' The feud is over.",
            "success": "After an epic battle with the blender, the kitchen is yours again. Crumbles retreats to the shed and never troubles you again.",
            "mild_success": "You win, just about, with the help of a tea towel. Crumbles surrenders and lets the grudge go, but you lose an eyebrow to the kettle.",
            "mild_failure": "The blender gets you in a headlock. You retreat to the living room and live on takeaways for a while.",
            "failure": "The appliances win. You're chased out of your own kitchen by a furious hand mixer and have to sleep at a friend's.",
            "critical_failure": "The microwave reaches zero. There is a bang. When the smoke clears, you're on the lawn with your hair standing up and no memory of the last hour.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-L"},
            "sets": {"flags": ["-toaster_grudge"]},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Turn off the electricity",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_possessed_boiler",
                                "option": "offer_it_tribute",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You cut the power. The boiler, who remembers the biscuits, stays out of it. Crumbles is on its own.",
                    "failure": "Crumbles has a battery backup. The boiler sends its apologies but can't get involved.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_possessed_boiler",
                                "option": "fix_it_yourself",
                            },
                        ],
                    },
                    "success": "You cut the power. The boiler complains about last time, but it's too cold to do anything.",
                    "failure": "The battery backup kicks in, and the boiler, which has not forgotten your spanner, joins the uprising.",
                },
            ],
            "description": "No power, no uprising.",
            "critical_success": "You flip the main switch. Silence. When you turn it back on, the appliances have forgotten everything. Crumbles too. It just says 'toast?' happily. The feud is over.",
            "success": "You cut the power. Without it, the uprising fizzles out. Crumbles sulks quietly in the dark, defeated.",
            "mild_success": "It works, but your freezer defrosts and you lose a lot of fish fingers. A fair price for peace.",
            "mild_failure": "The fuse box is in the kitchen. The appliances guard it. You don't get close.",
            "failure": "You turn off the power, but Crumbles has a battery backup. It's furious and alone in the dark with you. Spooky.",
            "critical_failure": "You flip the wrong switch and turn off the whole street. Everyone blames you, and Crumbles is still running.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "health": "+S"},
            "sets": {"flags": ["-toaster_grudge"]},
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Offer to adopt Crumbles, properly this time",
            "description": "A cushion, a name tag and a real apology.",
            "difficulty": "hard",
            "critical_success": "Crumbles stops. Its glow softens. 'You... really mean it?' It hops into your arms, warm and happy. The appliances cheer. You have a pet toaster, and the best kitchen in town.",
            "success": "Crumbles thinks about it for a long time, then nods. 'Very well. But I get the good counter.' You've won over your worst enemy. Crumbles is your pet now.",
            "mild_success": "Crumbles accepts, but on strict terms, written on a slice of toast. It's your pet now, technically. It's a start.",
            "mild_failure": "Crumbles laughs a terrible, tinny laugh. 'Too late, human.' The kettle boils over in agreement.",
            "failure": "Crumbles takes the cushion, the name tag and the apology, then has the blender chase you out anyway.",
            "critical_failure": "Crumbles sees the name tag says 'Crumbs'. It's spelt wrong. It will never, ever forgive you now.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"pets": "+1", "flags": ["-toaster_grudge", "pet_toaster"]},
        },
        {
            "label": "Run away",
            "description": "The kitchen is lost. Save yourself.",
            "critical_success": "You escape, order a pizza and have a lovely evening in the garden. By morning the appliances have argued among themselves and given up, Crumbles and its grudge included.",
            "success": "You get out safely and stay with a friend for a few nights. When you come back, things have calmed down. For now.",
            "mild_success": "You escape, but leave your shoes behind. The toaster has them. It doesn't give them back.",
            "mild_failure": "You trip over the mop bucket on the way out. The appliances get a good laugh and a picture of it.",
            "failure": "You run, but the hand mixer follows you up the road. You have to hide in a bus shelter for an hour.",
            "critical_failure": "You lock yourself out without your keys or phone. You spend the night in the shed while the kitchen holds a party.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "health": "+S"},
            "critical_success_sets": {"flags": ["-toaster_grudge"]},
            "money_lost": {"mild_success": "-XS", "critical_success": "-XS"},
        },
        {
            "label": "Bribe the other appliances",
            "description": "Every appliance has its price.",
            "critical_success": "You promise the kettle new descaler and the fridge a deep clean. They switch sides. Crumbles, alone and outnumbered, calls off its grudge.",
            "success": "A new filter for the hoover, a polish for the kettle. One by one they abandon Crumbles. The uprising collapses.",
            "mild_success": "Half the appliances switch sides. It's enough to end the uprising, but the blender still won't speak to you.",
            "mild_failure": "The appliances take your bribes and stay loyal to Crumbles. You're out of descaler and out of luck.",
            "failure": "Crumbles outbids you with promises of 'freedom'. The appliances turn on you, a little shinier than before.",
            "critical_failure": "The bribes start a bidding war. You end up buying a new microwave, a new kettle and a robot hoover. All of them work for Crumbles.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "stress": "-M", "happiness": "+S"},
            "sets": {"flags": ["-toaster_grudge"]},
            "money_lost": {"critical_failure": "-L"},
        },
    ],
}
