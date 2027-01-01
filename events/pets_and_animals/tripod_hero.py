# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_rescue_centre [pets_and_animals/rescue_centre.py]: adopt_the_wobbly_dog (in 6 to 18 days)
# --- End of story links ---

# Tripod, the wobbly dog from the rescue centre, has a big day.

EVENT = {
    "id": "pet_tripod_hero",
    "title": "Tripod Has Found Something",
    "description": "Tripod, the three-legged dog you brought home from the rescue centre, is at the back door with his tail going like a propeller. He keeps falling over with excitement, getting up and pointing himself at the woods. He has found something and he needs a second opinion.",
    "once": True,
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "after": {
        "event": "pet_rescue_centre",
        "option": "adopt_the_wobbly_dog",
        "outcome": ["win", "loss"],
        "in_days": [6, 18],
    },
    "options": [
        {
            "label": "Follow him",
            "description": "Boots on.",
            "critical_success": "He leads you to a rusty tin of old coins under an oak. The museum pays a very handsome sum, and Tripod gets his name on a little card.",
            "success": "He's found a lost wallet. The owner is so pleased there's a reward, and a biscuit for the hero.",
            "mild_success": "It's one good boot. He's thrilled, so you are too.",
            "mild_failure": "It's a very old pasty. He won't be parted from it.",
            "failure": "He leads you through every bramble in the county and forgets what he was doing.",
            "deadly": "Followed a three-legged dog into a wasps' nest",
            "critical_failure": "It's a wasps' nest. Tripod is much faster on three legs than you are on two. Tripod gets home for tea. You don't.",
            "checks": {
                "fitness": 1,
            },
            "critical_success_effects": {"money": 800},
            "effects": {
                "happiness": "+M",
                "money": "+S",
                "fitness": "+S",
            },
        },
        {
            "label": "Give him a fuss instead",
            "conduct": "kind",
            "description": "He's a good boy whatever it was.",
            "critical_success": "He forgets the woods entirely and sleeps on your feet all afternoon. You haven't been this calm in months.",
            "success": "A long belly rub settles the matter. Excellent afternoon.",
            "mild_success": "He accepts the fuss but keeps one eye on the trees.",
            "mild_failure": "He goes without you and comes back extremely muddy.",
            "failure": "He sulks under the table and refuses his tea.",
            "critical_failure": "He brings the something to you instead. It was in the woods for a reason.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-L",
            },
        },
        {
            "label": "Send him to fetch it",
            "description": "He knows where it is.",
            "critical_success": "He returns with a gold ring and the air of a dog who does this all the time.",
            "success": "He fetches back your own lost glove from last winter. Marvellous.",
            "mild_success": "He brings back half of it, whatever it was.",
            "mild_failure": "He brings back a different, worse thing.",
            "failure": "He brings back a neighbour's washing, pegs and all.",
            "critical_failure": "He brings back an angry badger's front door.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
