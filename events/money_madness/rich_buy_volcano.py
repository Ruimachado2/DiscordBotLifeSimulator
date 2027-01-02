# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_volcano_rumbles [money_madness/volcano_rumbles.py]: buy_the_volcano on a win (in 6 to 15 days)
# --- End of story links ---

# Too Rich to Function

EVENT = {
    "id": "money_buy_volcano",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"min": 250}},
    "title": "Too Rich to Enjoy Anything",
    "description": (
        "You have so much money that buying normal things no longer makes you happy. Late one night, a website called LuxuryNonsense.biz makes you an amazing offer.\n\nToday you can choose: a volcano that has been used a little, a solid gold hamster wheel, or a private island shaped exactly like your face."
    ),
    "options": [
        {
            "label": "Buy the volcano",
            "description": "Every evil villain starts somewhere.",
            "critical_success": (
                "Your volcano is so beautiful that a worldwide club of evil villains lets you join. Your barbecues at the top become famous."
            ),
            "success": (
                "Your volcano is asleep, cosy and has excellent views. You have barbecues at the top. Guests say it is 'hot, in every way'."
            ),
            "mild_success": (
                "The volcano is lovely but grumbles every night like a hungry "
                "stomach. Guests enjoy the barbecues and leave before "
                "dessert, just in case."
            ),
            "mild_failure": (
                "The volcano coughs out a small cloud of ash during dinner. You only get a small burn, but the sausages have turned to stone."
            ),
            "failure": (
                "The volcano was not as fast asleep as the advert said. It erupts during your party for the new house. The lava destroys your deckchairs and, worse, makes you look very silly."
            ),
            "critical_failure": (
                "The volcano erupts as you sign the papers to buy it. You ride down the mountain on a melting deckchair and wake up in hospital, with no eyebrows."
            ),
            "checks": {"money": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": -200},
            "failure_effects": {"health": -30},
            "sets": {"personality": {"spender": "+1"}},
            "deadly": "Fell into their own volcano at the housewarming",
        },
        {
            "label": "Solid-gold hamster wheel",
            "description": "For the hamster you don't have yet.",
            "critical_success": (
                "Lord Whiskerton becomes the most famous hamster alive. The "
                "wheel is so big you both run on it every morning, and you've "
                "never felt better."
            ),
            "success": (
                "You adopt a hamster called Lord Whiskerton who runs on his golden wheel very proudly. He becomes famous online and sells his own perfume."
            ),
            "mild_success": (
                "Lord Whiskerton loves the wheel but only runs when someone "
                "is watching. You spend your evenings applauding a hamster. "
                "It's oddly good exercise."
            ),
            "mild_failure": (
                "Lord Whiskerton takes one look at the golden wheel and moves "
                "into the cardboard box it came in. You own a very expensive "
                "ornament."
            ),
            "failure": (
                "The wheel weighs 400 kilos. It rolls out of the delivery "
                "van, down the hill and into the town fountain. The "
                "council sends you an invoice and a very confused hamster."
            ),
            "critical_failure": (
                "The wheel spins so fast it tears off its stand, rolls "
                "through three gardens and flattens a prize marrow. Lord "
                "Whiskerton is fine. Your lawyer is busy."
            ),
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "health": "+M", "money": -120},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
            "money_lost": {"critical_failure": "-M", "failure": "-M"},
            "standing": {"failure": {"council": "-1"}},
            "conditions": {"cast": {"hamster": "unmet"}},
        },
        {
            "label": "A solid-gold wheel for Gerald",
            "description": "He's earned it. He'd say so himself.",
            "conditions": {"cast": {"hamster": "met"}},
            "critical_success": "Gerald becomes the most famous hamster alive. The wheel is so big you both run on it every morning, and you've never felt better.",
            "success": "Gerald runs on solid gold with tremendous dignity and looks at you as if to say 'about time'.",
            "mild_success": "Gerald loves the wheel but only runs when you applaud. You applaud most evenings. It's oddly good exercise.",
            "mild_failure": "Gerald takes one look at the golden wheel and moves into the cardboard box it came in. You own a very expensive ornament.",
            "failure": "The wheel weighs 400 kilos and rolls down the hill. Gerald watches it go and returns to his plastic one. The council invoices you for the fountain.",
            "critical_failure": "The wheel tears off its stand, rolls through three gardens and flattens a prize marrow. Gerald denies everything. Your lawyer is busy.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "health": "+M", "money": -120},
            "money_lost": {"critical_failure": "-M", "failure": "-M"},
            "standing": {"failure": {"council": "-1"}},
        },
        {
            "label": "The face-shaped island",
            "description": "Your face. In the ocean. Forever.",
            "critical_success": (
                "Your island is voted the eighth wonder of the world. Holiday ships queue to sail past your chin and everyone on board waves."
            ),
            "success": (
                "Sailors use your island's nose as a landmark. Tourists pay "
                "to picnic on your eyebrows. Somehow, it turns a profit."
            ),
            "mild_success": (
                "The island is a perfect likeness, except one ear that is "
                "slowly sinking. Tourists still visit, mostly to watch it go."
            ),
            "mild_failure": (
                "The island arrives the wrong way round, like in a mirror. It looks like you, but wrong, like a photo taken by a stranger. Visitors find it strange."
            ),
            "failure": (
                "The sea slowly wears your island away, giving it a moustache and then a frown. A school book now calls it 'Grumpy Isle'. Children everywhere learn your disappointed face."
            ),
            "critical_failure": (
                "A storm reshapes your island into your dentist's face. Your dentist "
                "is thrilled. You have paid a fortune for a national monument "
                "to someone else."
            ),
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": -250},
            "money_gained": {"success": "+L"},
        },
        {
            "label": "Give it all to a pigeon charity",
            "description": "Generosity, but make it weird.",
            "critical_success": (
                "The pigeons name a city square after you and all agree never to land on your head again. People will remember you for it."
            ),
            "success": (
                "The pigeons build you a statue out of breadcrumbs. You feel "
                "warm, fuzzy and oddly respected by birds everywhere."
            ),
            "mild_success": (
                "The charity is real but very small. They thank you with a "
                "single framed breadcrumb and promise to spend the money "
                "wisely. You mostly believe them."
            ),
            "mild_failure": (
                "Half your donation goes on breadcrumbs, the other half on a "
                "pigeon-sized yacht. They send a thank-you card. It's mostly "
                "feathers."
            ),
            "failure": (
                "The charity was just one pigeon in a tiny hat. He has "
                "spent your donation on more tiny hats. He will not be "
                "taking questions."
            ),
            "critical_failure": (
                "The charity was secretly a gang of pigeon criminals. Your money pays for birds to make a mess on statues all over the city, and your name is on the sign."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-L", "social": "+M", "money": -100},
        },
    ],
}
