# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wolf_bitten [werewolf/bitten_in_the_woods.py]: offer_it_the_rest_of_the_sausages on a win (in 6 to 15 days)
# --- End of story links ---

# A Parcel of Sausages

EVENT = {
    "id": "post_sausage_parcel",
    "conditions": {
        "form": "human",
    },
    "after": {
        "event": "wolf_bitten",
        "option": "offer_it_the_rest_of_the_sausages",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "title": "A Parcel of Very Good Sausages",
    "description": "A parcel tied with string and smelling strongly of butcher's has arrived. The label says TO THE GENEROUS CAMPER. There's a muddy paw print where the stamp should be.",
    "options": [
        {
            "label": "Fry the lot",
            "description": "A gift is a gift.",
            "critical_success": "The best sausages ever made. Underneath is a roll of notes and the word THANKS, spelled with effort.",
            "success": "Magnificent. You eat them standing up.",
            "mild_success": "Good, if slightly hairy.",
            "mild_failure": "You burn the first six.",
            "failure": "You eat far too many and lie on the floor.",
            "critical_failure": "They'd been in the post a while. So are you, in the bathroom.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "health": "+XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Hand them round the neighbours",
            "description": "There are far too many.",
            "critical_success": "A street barbecue starts, and everybody raises a glass to you.",
            "success": "Everyone's delighted and nobody asks about the paw print.",
            "mild_success": "Two neighbours take some. One is vegetarian and says so at length.",
            "mild_failure": "Somebody asks about the paw print.",
            "failure": "A neighbour's dog gets the parcel first.",
            "critical_failure": "The whole street thinks you catch animals you shouldn't.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Leave a thank-you at the woods",
            "description": "Manners matter after dark.",
            "critical_success": "Something howls a very warm reply, and your lost torch is on the step next morning, with a new one.",
            "success": "The note is gone by morning. A friendly scratch is left on the gate.",
            "mild_success": "The note's gone. So is the gate.",
            "mild_failure": "You can't find the same spot and leave it at a picnic table.",
            "failure": "You get rained on all the way there and back.",
            "critical_failure": "You walk into a bramble in the dark and stay there some time.",
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
