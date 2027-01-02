# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   ghost_critics_collection [supernatural/critics_collection.py]: let_the_ghost_pick_your_outfit (in 6 to 12 days)
# --- End of story links ---

# The Wardrobe With Opinions

EVENT = {
    "id": "ghost_possessed_wardrobe",
    "conditions": {
        "not_happened": [
            {
                "event": "ghost_possessed_wardrobe",
                "option": "buy_a_new_unhaunted_wardrobe",
                "outcome": "win",
            }
        ]
    },
    "title": "The Wardrobe With Opinions",
    "description": (
        "Your wardrobe is possessed by the spirit of a fashion critic who "
        "died in 1963. Every morning when you open it, a disembodied voice "
        'sighs "oh, darling, no".\n\n'
        "Today it has locked itself and refuses to release any clothes until "
        'you "make better choices". You are in your pyjamas and have to '
        "leave in ten minutes."
    ),
    "options": [
        {
            "label": "Let the ghost pick your outfit",
            "description": "Total surrender to the spirit of style.",
            "critical_success": "The ghost dresses you like a film star. Strangers ask for photos, a magazine wants an interview, and the wardrobe takes all the credit.",
            "success": "The ghost dresses you in a velvet suit and a cape. You look absolutely incredible. Strangers applaud in the street and someone asks for your tailor.",
            "mild_success": "The outfit is gorgeous, but one sleeve is longer than the other. The ghost insists it's high fashion. People are mostly kind.",
            "mild_failure": "The ghost picks a fur coat in July. You look marvellous and sweat all day. The wardrobe says suffering is part of style.",
            "failure": "The ghost has not updated its taste since 1963. You spend the day in a frilly shirt, a top hat and old-fashioned shoe covers, and a pigeon tries to nest in your hat.",
            "critical_failure": "The ghost dresses you as Elizabeth I, ruff and all. You get stuck in the bus doors and end up in the local paper.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "The velvet suit and cape. {partner} goes very quiet, then asks if the wardrobe does requests.",
                    "failure": "A ruffled shirt from 1963. {partner} walks several paces behind you all day.",
                }
            ],
        },
        {
            "label": "Go out in your pyjamas",
            "description": "Confidence is the best outfit.",
            "critical_success": "Your dinosaur pyjamas become the season's must-have. A shop copies them by Thursday, and the wardrobe grudgingly asks where you got them.",
            "success": "You stride out in dinosaur pyjamas with total confidence. By lunchtime, three people have asked where you got them. You've started a trend.",
            "mild_success": "People love the pyjamas, but a small child decides you're a real dinosaur and follows you around all day, roaring.",
            "mild_failure": "A neighbour presses a pound into your hand out of sympathy. You keep walking, a little less confidently.",
            "failure": "It starts raining. Then it starts hailing. Your dinosaur pyjamas are soaked, soggy and somehow also shrinking. The wardrobe laughs for an hour.",
            "critical_failure": "Your pyjama bottoms catch in the lift doors and stay on the fourth floor. You don't. The wardrobe sends the lift a thank-you note.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"failure": "-XS"},
            "money_gained": {"mild_failure": 1},
        },
        {
            "label": "Argue with the wardrobe",
            "description": "Debate fashion with a dead critic.",
            "critical_success": "Your speech on trainers is so moving the ghost writes a five-star review of it, unlocks itself and lends you a lovely hat.",
            "success": "You make a passionate case for comfortable trainers. The ghost is moved to tears (which drip out of the keyhole) and agrees to a compromise.",
            "mild_success": "You win the argument on trainers but lose it on socks. You leave the house in odd socks, by agreement.",
            "mild_failure": "The argument ends in a draw. The wardrobe releases exactly one shoe. You go out in one shoe and one slipper.",
            "failure": "The ghost has fifty years of practice being rude about clothes. It devastates you with a single comment about your favourite jumper. You'll never wear it again.",
            "critical_failure": "The ghost destroys your arguments, then your jumper, then your confidence. You now dress out of the laundry basket.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"intelligence": "+M", "happiness": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "season_spooky_matching_costume"}]},
                    "success": "You bring up the skeleton chef costume. It was very well made. The ghost admits you can do more than one style.",
                    "failure": "'And that SKELETON CHEF,' says the wardrobe. It has been saving this since the party.",
                }
            ],
        },
        {
            "label": "Buy a new, unhaunted wardrobe",
            "description": "A new one, out of a box.",
            "critical_success": "The new wardrobe goes up in twenty minutes with no spare screws. The ghost moves next door and starts reviewing the neighbour's coats.",
            "success": "You build a new wardrobe with only two leftover screws. The old ghost moves into the neighbour's chest of drawers, and you can hear it criticising them through the wall.",
            "mild_success": "The new wardrobe works, but the door only opens at one precise angle. At least it doesn't comment on your trousers.",
            "mild_failure": "The new wardrobe is fine, but the ghost now haunts the instruction booklet. Every time you open it, it sighs at diagram four.",
            "failure": 'You spend six hours building it and it collapses into a pile of boards. Then the boards start sighing "oh, darling, no". The ghost has followed you.',
            "critical_failure": "The new wardrobe topples on top of you, and the old one climbs on top of that to make its point. That is the end of you. Both wardrobes agree it wasn't your colour anyway.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S", "money": "-L"},
            "deadly": "Flat-packed by a jealous wardrobe",
        },
    ],
}
