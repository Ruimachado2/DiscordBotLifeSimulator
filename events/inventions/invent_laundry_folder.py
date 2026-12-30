# The Self-Folding Laundry Basket

EVENT = {
    "id": "invent_laundry_folder",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Self-Folding Laundry Basket",
    "description": (
        "You've built a laundry basket that folds your clothes as they "
        "go in. It's mostly string, a fan and hope. So far it has folded "
        "one sock correctly and two jumpers into what looks like an owl.\n\n"
        "It is waiting, rattling slightly, for its first full load."
    ),
    "options": [
        {
            "label": "Test it with a full load",
            "description": "No coward ever folded a shirt.",
            "critical_success": "Every item comes out folded as if in a shop. A passing clothing company rings you and asks about the patent.",
            "success": "The load comes out neatly folded, apart from one hat. You feel like a genius with a very tidy airing cupboard.",
            "mild_success": "Most of the clothes are folded, and the rest are folded into interesting shapes. A good start.",
            "mild_failure": "The basket folds your clothes so tightly they will not unfold again. Your wardrobe is now a pile of tiny bricks.",
            "failure": "The basket jams and spits a pair of trousers into the ceiling light. You spend an hour on a chair retrieving them.",
            "critical_failure": "The fan blows every item out of the window into the street. Neighbours return your pants over the next week, one at a time.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Take it to a market stall",
            "description": "Demonstrate to the public.",
            "critical_success": "A crowd forms, people clap at every fold, and you sell every spare basket you have. A local radio station asks for an interview.",
            "success": "You sell a few baskets and a hundred chats. It's a pleasant Saturday.",
            "mild_success": "People stop to watch, politely, and one person buys a basket as a gift for a relative they dislike.",
            "mild_failure": "The basket folds the stall owner's apron by mistake. You are asked to move on.",
            "failure": "The basket eats a customer's scarf. Refunds and apologies follow, and you pay up.",
            "critical_failure": "The basket folds a customer's coat while they're still wearing it. There is an emergency, a fire brigade and a very awkward afternoon.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Give it to your most chaotic friend",
            "description": "The ultimate test.",
            "critical_success": "Your friend's floor is clear for the first time in years. They write you a heartfelt note and send a cake.",
            "success": "The basket copes better than expected and your friend is grateful and slightly stunned.",
            "mild_success": "The basket manages half of the pile and then retires with a click. It's still a fine effort.",
            "mild_failure": "The basket meets a mountain of laundry and goes off to sulk in a corner. You come to collect it later.",
            "failure": "The basket is lost in your friend's flat and cannot be found. You are told it's 'probably under something'.",
            "critical_failure": "The basket melts down under the weight of your friend's laundry and the flat smells of hot string for a week.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+S"},
        },
        {
            "label": "Fold the washing by hand and keep it as a hobby",
            "description": "Maybe the basket doesn't need to work.",
            "critical_success": "You discover you love folding. You get quick, neat and tranquil, and a friend asks you to teach a class.",
            "success": "It is calming, orderly and a good use of an evening. The basket watches in respectful silence.",
            "mild_success": "You fold nearly everything, and it's relaxing. The basket sits in a corner holding your socks.",
            "mild_failure": "You get a bit of a backache and your shirts look like they have lost an argument.",
            "failure": "You spend hours folding, then find a whole second load of washing and cry a little.",
            "critical_failure": "You fold one sock into an origami swan, then forget to fold anything else for a month. The pile grows, the basket judges you.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"stress": "-M", "fitness": "+XS"},
        },
    ],
}
