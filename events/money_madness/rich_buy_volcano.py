# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_volcano_rumbles [money_madness/volcano_rumbles.py]: buy_the_volcano on a win (in 6 to 15 days)
# --- End of story links ---

# Too Rich to Function

EVENT = {
    "id": "money_buy_volcano",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"min": 250}},
    "title": "Too Rich to Function",
    "description": (
        "You have so much money that ordinary purchases no longer bring "
        "you joy. Late one night, a website called LuxuryNonsense.biz "
        "offers you the deal of a lifetime.\n\n"
        "Today's options: a slightly used volcano, a solid-gold hamster "
        "wheel, or a private island shaped exactly like your face."
    ),
    "options": [
        {
            "label": "Buy the volcano",
            "description": "Every villain starts somewhere.",
            "critical_success": (
                "Your volcano is so stunning that an international society of "
                "villains makes you an honorary member. The rim barbecues are "
                "legendary."
            ),
            "success": (
                "Your volcano is dormant, cosy and has excellent views. You "
                "host barbecues on the rim. Guests rate it 'hot, in every "
                "sense'."
            ),
            "mild_success": (
                "The volcano is lovely but grumbles every night like a hungry "
                "stomach. Guests enjoy the barbecues and leave before "
                "dessert, just in case."
            ),
            "mild_failure": (
                "The volcano coughs up a small cloud of ash during dinner. "
                "You get away with a light burn, but the sausages are now "
                "geological."
            ),
            "failure": (
                "The volcano was not as dormant as advertised. It erupts "
                "during your housewarming party. The lava destroys your "
                "deckchairs and, more importantly, your dignity."
            ),
            "critical_failure": (
                "The volcano erupts as you sign the deed. You surf down the "
                "mountain on a melting deckchair and wake up in hospital, "
                "eyebrows missing."
            ),
            "checks": {"money": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": -200},
            "failure_effects": {"health": "-XL"},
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
                "You adopt a hamster called Lord Whiskerton who runs on his "
                "golden wheel with tremendous dignity. He becomes a social "
                "media icon with his own fragrance line."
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
                "Your island is voted the eighth wonder of the world. Cruise "
                "ships queue to sail past your chin and everyone on deck "
                "waves."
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
                "The island arrives mirrored. It looks like you, but wrong, "
                "like a photo of you taken by a stranger. Visitors find it "
                "unsettling."
            ),
            "failure": (
                "Erosion slowly gives your island a moustache, then a frown. "
                "A geography textbook now labels it 'Grumpy Isle'. Children "
                "everywhere learn your disappointed expression."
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
                "The pigeons name a city square after you and agree, by "
                "unanimous coo, never to land on your head again. A true "
                "legacy."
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
                "The charity was a front for a pigeon crime syndicate. Your "
                "donation funds a city-wide statue-soiling campaign, and your "
                "name is on the plaque."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-L", "social": "+M", "money": -100},
        },
    ],
}
