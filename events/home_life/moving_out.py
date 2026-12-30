# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_moving_out [home_life/after_home_moving_out.py]: move_into_the_shed on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Flying the Nest
# Once you're an adult, your parents start hinting. Moving out means
# paying rent every day from now on.

EVENT = {
    "id": "home_moving_out",
    "stages": ["young_adult", "adult"],
    "conditions": {"living": "parents"},
    "weight": 6,
    "title": "Flying the Nest",
    "description": (
        "You come home to find your bedroom has been turned into a "
        "home gym. Your bed is now in the garden shed. Your dad has "
        "left a newspaper on the kitchen table with flat adverts "
        'circled in red and the words "NO PRESSURE" written on top.\n\n'
        "From now on, wherever you live, someone has to pay rent."
    ),
    "options": [
        {
            "label": "Get a place of your own",
            "description": "Freedom! Expensive, expensive freedom.",
            "critical_success": "Your new flat has a view, a working shower and a neighbour who bakes. You throw a housewarming with cereal for thirty people. Best night of your life.",
            "success": "Your new flat is tiny, but it's YOURS. You eat cereal for dinner on the floor and it's glorious.",
            "mild_success": "Your new flat is lovely, but the 'kitchen' is a kettle on the windowsill. You live on toast and pride.",
            "mild_failure": "The flat is yours, but the walls are so thin you can hear your neighbour think. They think about crisps a lot.",
            "failure": "The flat has a resident pigeon that came with the lease. It pays no rent and has more rights than you.",
            "critical_failure": "The flat floods, the pigeon moves its family in and the landlord turns out to be your old head teacher. You've signed for a year.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "money": "-XL", "stress": "+S"},
            "sets": {"living": "own_place"},
            "failure_sets": {"living": "own_place"},
        },
        {
            "label": "Move in with flatmates",
            "description": "Cheaper rent, more chaos.",
            "critical_success": "Your flatmates are a chef, a massage therapist and a retired spy who does all the ironing. You never want to leave.",
            "success": "Your flatmates are a retired clown, a nervous wizard and a very tidy ferret owner. It's perfect.",
            "mild_success": "Your flatmates are lovely, but one plays the bagpipes at 7 a.m. To be fair, they're getting better.",
            "mild_failure": "Your flatmates are fine, but nobody washes up. The sink now has its own ecosystem and a name: Gary.",
            "failure": "One flatmate labels every single item in the fridge, including the light bulb.",
            "critical_failure": "One flatmate is a professional mime, one sleeps in the bath and one is a goat. Nobody will say whose goat it is. It eats your post.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "-M"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"},
        },
        {
            "label": "Move into the shed",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_shrink_ray",
                            },
                        ],
                    },
                    "mild_success": "A shed is a shed. You keep expecting to find a very small lawnmower. It'll do.",
                    "success": "You've done your best work in a shed before. You hang fairy lights and live like royalty.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "invent_garage_disaster"}],
                        "not_happened": [
                            {"event": "invent_garage_disaster", "option": "sell_it_to_a_neighbour"}
                        ],
                    },
                    "mild_success": "You move in with the parts left over from building your Automatic Everything Machine. They hum at night.",
                    "success": "You rig up the parts left over from your Automatic Everything Machine to make your bed every morning. Your parents are jealous.",
                    "failure": "The leftover parts from your machine object to a lodger. So do the hedgehogs. They've formed an alliance.",
                },
            ],
            "description": "Technically you've moved out.",
            "critical_success": "Your shed is so stylish that a home makeover show films it. Your parents ask if they can move in. You say you'll think about it.",
            "success": "You fit the shed with fairy lights and a beanbag. Your parents admit it looks better than the house.",
            "mild_success": "The shed is cosy, but the lawnmower lives there too and refuses to budge. You fall asleep next to it every night.",
            "mild_failure": "The shed is fine until it rains. Then it is a small, damp boat with your bed in it.",
            "failure": "A family of hedgehogs disputes your claim to the shed. They have the numbers.",
            "critical_failure": "The hedgehogs take the shed, the lawnmower and your duvet. You spend the night on the trampoline under a beach towel.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"money": "+XS", "happiness": "+S", "social": "-S"},
        },
        {
            "label": "Refuse to leave",
            "description": "Chain yourself to the fridge.",
            "critical_success": "Your parents give up, turn the gym back into your bedroom and bring you breakfast in bed as a peace offering. Total victory.",
            "success": "Your parents give up. You may stay, as long as you never touch the thermostat again.",
            "mild_success": "You can stay, but your bed stays in the shed. You sleep in the home gym, on the rowing machine.",
            "mild_failure": "Your parents gently cut the chain, pack your things and drive you to a flatshare. They do it lovingly, but they don't look back.",
            "failure": 'Your parents change the locks and leave your stuff on the lawn with a "FREE" sign. Your neighbour takes your bed.',
            "critical_failure": "Your parents sell the house with you still chained to the fridge. The new owners keep the fridge. You move into a flatshare with a chain and a magnet.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"happiness": "-M", "money": "-S"},
            "failure_sets": {"living": "shared"},
        },
    ],
}
