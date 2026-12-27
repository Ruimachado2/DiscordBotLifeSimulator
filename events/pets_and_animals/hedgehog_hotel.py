# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_hedgehog_lodgers [pets_and_animals/hedgehog_lodgers.py]: build_them_a_proper_hotel on a win (in 6 to 16 days)
# --- End of story links ---

# The Hedgehog Hotel

EVENT = {
    "id": "pet_hedgehog_hotel",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Hedgehog Hotel",
    "description": (
        "A hedgehog has moved into the pile of leaves at the bottom of your garden. It has put a tiny stick across the entrance. You are fairly sure that means 'Do Not Disturb'.\n\n"
        "Over the week, three more hedgehogs have checked in. One had luggage."
    ),
    "options": [
        {
            "label": "Build them a proper hotel",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "pet_badger_tenant", "option": "sign_the_agreement"}]
                    },
                    "success": "The badger in the shed looks over your plans and suggests a porch. The hedgehogs leave glowing reviews.",
                    "failure": "You build it next to the badger. The hedgehogs send back a very curt note.",
                }
            ],
            "description": "Bricks, straw, a nice little sign.",
            "critical_success": "Your hedgehog hotel gets five stars from the whole garden and a feature in the local newsletter. The staff of one hedgehog is delighted.",
            "success": "The hotel is a success. The hedgehogs leave glowing reviews, in the form of snoring.",
            "mild_success": "The hotel is a bit draughty, but occupancy is high and a frog has been spotted in the lobby.",
            "mild_failure": "The hedgehogs say the hotel is 'quite small', and they do not say it nicely.",
            "failure": "You build the hotel in the wrong place and a hedgehog sends back a very curt note.",
            "critical_failure": "You build the hotel on top of the old leaf pile. The hedgehogs picket your back door for a week.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+L", "intelligence": "+XS", "money": "-XS"},
        },
        {
            "label": "Leave them a snack",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {"flags": ["hedgehog_friends"]},
                    "success": "The hedgehogs, your old hotel guests, have been expecting you. A nod, one professional to another.",
                    "failure": "After the hotel, they expected better than this. The soggy snack is taken as a gesture of disrespect.",
                }
            ],
            "description": "Strictly the right kind. No milk.",
            "critical_success": "You leave a perfect plate of cat food. The hedgehogs gather and leave a neat pile of leaves in thanks. It's a wonderful moment.",
            "success": "You leave a snack and they approve. A hedgehog nods at you, as one professional to another.",
            "mild_success": "They eat the snack but ignore the napkin, which was a nice touch.",
            "mild_failure": "A fox takes the snack and sits in the leaves looking guilty.",
            "failure": "The snack goes soggy overnight and the hedgehogs take it as a gesture of disrespect.",
            "critical_failure": "You leave the wrong food. A hedgehog, offended, leaves a one-star review on a leaf.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Tell the neighbours about it",
            "description": "Community engagement.",
            "critical_success": "The neighbours rally, build a tiny fence and a tiny speed bump, and the whole street holds a hedgehog night. It is an enormous success.",
            "success": "A few neighbours bring tiny gifts. You get three bird tables, one of which is for hedgehogs.",
            "mild_success": "A neighbour says they've got one too, but they may be thinking of a pinecone.",
            "mild_failure": "A neighbour calls the council, who send a form. The form has a hedgehog on it.",
            "failure": "The neighbours demand to see the hedgehogs. The hedgehogs have gone out for the evening.",
            "critical_failure": "The neighbours trample the leaf pile for a better look. The hedgehogs write a strongly worded nothing.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Do absolutely nothing",
            "description": "They're adults. They can manage.",
            "critical_success": "You leave them to it and later find a tiny stack of leaves outside your door. It's rent, probably.",
            "success": "You stay out of it. The hedgehogs stay out of you. A model friendship.",
            "mild_success": "You leave them alone and nothing happens, which is, in its way, restful.",
            "mild_failure": "You step on the leaf pile in the dark and disturb four hedgehogs and one grumpy bag of compost.",
            "failure": "You forget the hedgehogs and mow the lawn. They are not happy and make that clear.",
            "critical_failure": "You do nothing for so long that the hedgehogs open a gift shop.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
