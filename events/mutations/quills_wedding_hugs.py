# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mutation_quills_wedding_hugs [mutations/after_mutation_quills_wedding_hugs.py]: offer_high_fives_only on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Only for a character with quills. The one card here that can take a mutation away.

EVENT = {
    "id": "mutation_quills_wedding_hugs",
    "title": "Everyone Hugs at Weddings",
    "description": (
        "You've been invited to a wedding. It's going to be lovely: a marquee, a "
        "ceilidh, an inflatable swan. The invitation also says 'Hugs welcome!' in "
        "curly gold letters.\n\n"
        "The bride has asked, nicely, if you could 'do something about the spikes'."
    ),
    "conditions": {"flags": ["mut_quills"]},
    "weight": 3,
    "options": [
        {
            "label": "Have the quills waxed off for good",
            "description": "It's going to hurt. A lot. But no more spikes.",
            "critical_success": "The beautician is a genius. Every quill comes out cleanly, your skin is smooth as a pebble, and at the wedding you hug everyone twice.",
            "success": "It hurts like nothing else, but the quills are gone for good. You hug the bride and nobody bleeds.",
            "mild_success": "Most of them come out at the salon. The rest fall out by themselves during the first dance. You are smooth, and the floor is not.",
            "mild_failure": "The wax won't grip. You leave the salon in agony with every quill still in place, and slightly sticky.",
            "failure": "The quills fight back. The beautician needs a plaster on every finger, and you still look like a hedgehog.",
            "critical_failure": "Half the quills come out and the other half get angry. You arrive at the wedding looking like a dandelion clock that's been in a fight.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "money": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"flags": ["-mut_quills"]},
        },
        {
            "label": "Wrap yourself in bubble wrap",
            "description": "Safe hugs for all. Rustly, but safe.",
            "critical_success": "The bubble wrap is a sensation. Every hug pops, the children queue up for one, and the photographer says you're the best thing in the album.",
            "success": "You hug safely all night. You sound like a bag of crisps, but nobody gets hurt.",
            "mild_success": "It works, mostly. By the end of the night most of the bubbles have popped and a couple of quills are poking through.",
            "mild_failure": "The bubble wrap is too warm. You sweat so much during the ceilidh that you slide off the dance floor.",
            "failure": "Your quills pop every bubble in the first ten minutes. The noise sets off the car alarms and the bride cries.",
            "critical_failure": "You hug the inflatable swan by mistake. The bubble wrap does nothing. The swan does not survive. Neither does the marquee.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "money": "-S"},
        },
        {
            "label": "Offer high fives only",
            "description": "Your palms are the only soft bit.",
            "critical_success": "The high fives catch on. By the end of the night the whole wedding is high-fiving instead of hugging, and the groom says it's 'very you'.",
            "success": "You high-five your way round the marquee. It's a bit sporty for a wedding, but everybody likes you for it.",
            "mild_success": "Most people go for the high five. Two aunties go in for a hug anyway and leave with souvenirs.",
            "mild_failure": "The bride's grandad doesn't understand high fives and keeps trying to shake your elbow.",
            "failure": "Someone hugs you from behind during the speeches. There is a scream, then a long silence, then the first aid kit.",
            "critical_failure": "The best man goes for a flying chest bump. It's the shortest best man's speech in history, and it's mostly 'ow'.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Stay home and send a card",
            "description": "A nice card. Not spiky at all.",
            "critical_success": "Your card is so heartfelt that the bride reads it out during the speeches. You're the toast of a wedding you never went to.",
            "success": "You have a quiet night in with a takeaway. The happy couple send you a slice of cake in the post. It arrives mostly whole.",
            "mild_success": "You stay in. It's peaceful, though the wedding photos online look like a lot of fun.",
            "mild_failure": "You can hear the ceilidh from your house. It sounds amazing. You sit there, spiky and alone.",
            "failure": "The bride is hurt you didn't come. The card didn't help: your quills pierced the envelope.",
            "critical_failure": "The whole wedding party decides to bring the party to you. They all want hugs. You have to hide in the bath.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
    ],
}
