# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_roast_drain_inquiry [neighbours/roast_drain_inquiry.py]: pour_it_down_the_drain on extreme failure (next day), if its conditions hold
# --- End of story links ---

# The Homemade Perfume

EVENT = {
    "id": "rebel_homemade_perfume",
    "stages": ["teen"],
    "title": "The Homemade Perfume",
    "description": (
        "You have decided to make your own perfume from the garden. So far it "
        "is three petals, a bucket of rainwater and some of Dad's mint sauce.\n\n"
        "It smells like a roast dinner that has fallen in love with a pond."
    ),
    "options": [
        {
            "label": "Bottle it and wear it to school",
            "description": "Confidence is the main ingredient.",
            "critical_success": "Half your school year asks what the smell is. You say 'Pond Roast' without laughing and by Friday three shops want a bottle. You sell them the lot.",
            "success": "People do notice you, and a few say it is surprisingly nice. You keep a serious face and call it old-fashioned.",
            "mild_success": "Nobody says anything, which you decide counts as approval.",
            "mild_failure": "A wasp follows you from Maths to Geography. You make a very quiet new friend in the school sick room.",
            "failure": "The person next to you asks to move. Politely, but holding their nose.",
            "critical_failure": "Every dog within a mile of the school gathers at the gates and howls. You are sent home for the sake of the dogs.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "critical_success_effects": {"money": "+XL"},
        },
        {
            "label": "Add more mint sauce",
            "description": "The recipe clearly wants more.",
            "critical_success": "The extra mint somehow ties it all together. It smells like a spring picnic and your mum asks to borrow some.",
            "success": "It improves a lot. Now it smells like a roast dinner in a nice garden.",
            "mild_success": "It is slightly better, though the lamb is still very present.",
            "mild_failure": "It is now mostly mint sauce. You smell strongly of Sunday roast.",
            "failure": "The bottle fizzes, the lid pops and the landing carpet smells of mint for a month.",
            "critical_failure": "The bottle bursts in your bag. Your books are now mint scented and so is your reputation. Nobody will sit within three desks of you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "critical_failure_effects": {"social": "-M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Sell it to your cousins",
            "description": "A pound a squirt.",
            "critical_success": "The cousins pass it round the whole family and you clear a very handsome profit. Gran buys two.",
            "success": "Your cousins buy several squirts each, and one of them wants a refill.",
            "mild_success": "You sell a few squirts at a discount, mostly out of pity.",
            "mild_failure": "The cousins accept a free sample, sniff it and leave your garden without a word.",
            "failure": "The youngest cousin cries and the middle one tells Mum you tried to poison them.",
            "critical_failure": "The cousins demand their money back with extra. You pay it, and they still tell the entire family at Christmas.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+S"},
        },
        {
            "label": "Pour it down the drain",
            "description": "Learn from this and move on.",
            "critical_success": "The drain gurgles, then somehow gives off a lovely smell. The whole street thinks the council has done something nice.",
            "success": "It's gone, the kitchen smells of normal things again and you feel lighter.",
            "mild_success": "Gone, though the sink still smells a bit of roast dinner.",
            "mild_failure": "It gurgles back up in the bath that evening. The bath smells of Sunday, and the drain cleaner comes out of your money.",
            "failure": "The plumber asks why the pipes smell of lamb. You say it is a long story. It costs a fortune.",
            "critical_failure": "The whole street's drains start to smell of roast dinner. You pay for an emergency drain man, and across the road someone peeks through their curtain. They want to know who did this.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S", "happiness": "-XS", "money": "-M"},
            # Meets the nosy neighbour, for neighbours/roast_drain_inquiry.py.
            "critical_failure_sets": {"cast": {"neighbour": "+0"}},
            "money_lost": {"critical_failure": -80},
        },
    ],
}
