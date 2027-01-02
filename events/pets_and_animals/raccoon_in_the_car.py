# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   pet_raccoon_returns [pets_and_animals/raccoon_returns.py]: any option (in 10 days)
# --- End of story links ---

# The Lodger in the Back Seat
# Start of the raccoon story. Happens only once.

EVENT = {
    "id": "pet_raccoon_car",
    "followup": {"event": "pet_raccoon_returns", "in_days": 10},
    "weight": 0.5,
    "once": True,
    "conditions": {"flags": ["item_car"]},
    "title": "The Lodger in the Back Seat",
    "description": (
        "You open your car door and find a raccoon in the back seat. It has "
        "hung tiny curtains, arranged your old chip packets into a sofa and "
        "is watching cartoons on your phone, which it has apparently stolen.\n\n"
        "It looks up at you, annoyed, as if YOU are the one who has barged in."
    ),
    "options": [
        {
            "label": "Politely evict it",
            "description": "Knock first. Be respectful.",
            "critical_success": "The raccoon leaves happily, cleans the car on the way out and leaves you a thank-you note and your phone, fully charged.",
            "success": "You hand over an official letter telling it to leave. The raccoon reads it, nods seriously, packs a tiny suitcase and goes. It takes the curtains, which were yours.",
            "mild_success": "The raccoon leaves, but takes the curtains, the chip-packet sofa and your sunglasses. It waves them at you from a nearby bin.",
            "mild_failure": "The raccoon agrees to leave 'by the end of the month'. You take the bus for three weeks while it packs very, very slowly.",
            "failure": "The raccoon gets a lawyer. Not a real one, just a bigger raccoon in a waistcoat. You lose the car for three weeks while they argue.",
            "critical_failure": "The raccoon locks the doors from inside and honks the horn every night at 3 a.m. The neighbours blame you. The raccoon gets a fan club.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"mild_failure": "-XS", "mild_success": "-S", "success": "-XS"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Charge it rent",
            "description": "That back seat is a great place to live.",
            "critical_success": "The raccoon pays a year of rent in advance in shiny things, including a real diamond earring. You sell it and are now officially a landlord to wild animals.",
            "success": "The raccoon agrees to pay rent in shiny things. By the end of the month you own eleven bottle caps, a ring and somebody's medal.",
            "mild_success": "The raccoon pays, but mostly in bottle caps and half a sausage roll. One cap turns out to be quite rare. You sell it for a bit.",
            "mild_failure": "The raccoon pays the first week in buttons, then stops. When you knock, it pretends nobody's home. You can see it inside.",
            "failure": "The raccoon pays rent with your own wallet, which it took from your coat. It also kept the change.",
            "critical_failure": "The raccoon rents the back seat to three cousins and charges them more than it pays you. They throw parties. You have to knock to use your car.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+M"},
        },
        {
            "label": "Drive off with it inside",
            "conditions": {"experiences": ["driving"]},
            "description": "It can just come along, really.",
            "critical_success": "You and the raccoon drive to the coast, eat chips on the pier and watch the sunset. Strangers take photos. Possibly the best day of both your lives.",
            "success": "The raccoon turns out to be an excellent helper. It reads the map, picks great music and hisses at drivers who get too close. Best road trip ever.",
            "mild_success": "The raccoon is a fine co-pilot until it insists on stopping at every bin on the motorway. You get there eventually, smelling of chips.",
            "mild_failure": "The raccoon changes the radio every ten seconds and eats the map. You get completely lost and end up right back where you started.",
            "failure": "The raccoon grabs the wheel at the roundabout. You go round it nineteen times. A crowd gathers. Someone starts selling ice creams.",
            "critical_failure": "The raccoon locks you out at a petrol station and drives off without you. Your car is later spotted heading north, windows down, music up.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S", "stress": "-S"},
            "critical_failure_sets": {"flags": ["-item_car"]},
            "money_lost": {"critical_failure": "-XL"},
        },
        {
            "label": "Sell the car, raccoon included",
            "description": "Fully furnished. Pet-friendly.",
            "critical_success": "Two people who collect 'unusual cars' fight to buy it. You sell for many times the price and the raccoon writes nice things about you.",
            "success": "A buyer pays extra for the 'built-in security system'. You walk away richer and raccoon-free.",
            "mild_success": "You sell the car for a fair price, minus a hefty discount for 'tenant problems'. The raccoon waves goodbye from the back seat.",
            "mild_failure": "A buyer comes to look, but the raccoon hides under the seat until they leave. You drop the price twice. Nobody bites, except the raccoon.",
            "failure": "Nobody wants it. People all over the internet share your advert and call it the 'cursed car'. You are recognised in the supermarket.",
            "critical_failure": "The buyer turns out to be another raccoon in a long coat. It drives off in your car and pays you in a bag of acorns.",
            "checks": {"social": 1},
            "critical_success_effects": {"money": 700},
            "effects": {"money": "+S", "stress": "-S"},
            "sets": {"flags": ["-item_car"]},
            "critical_failure_sets": {"flags": ["-item_car"]},
        },
    ],
}
