# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_cake_wedding [food_disasters/cake_wedding.py]: let_it_go (in 8 to 16 days)
# --- End of story links ---

# The Runaway Wedding Cake

EVENT = {
    "id": "food_runaway_wedding_cake",
    "title": "The Runaway Wedding Cake",
    "description": (
        "You offered to take a friend's three-tier wedding cake to the "
        "venue in a taxi. Halfway there, at a red light, the cake opens the "
        "door, hops out and makes a run for it down the high street.\n\n"
        "The bride and groom on top are holding hands and looking back at "
        "you defiantly."
    ),
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Chase it on foot",
            "description": "Cakes can't run that fast. Can they?",
            "critical_success": "You catch it with a flying rugby tackle that somehow leaves it perfect. The wedding guests applaud your arrival. The cake looks grudgingly impressed.",
            "success": "You corner it in a bakery, where it was trying to blend in. Back in the taxi, no harm done.",
            "mild_success": "You catch it, minus a tier. The couple call it 'minimalist'.",
            "mild_failure": "The cake outruns you to the bus stop and gets on the number 12. You stand there out of breath.",
            "failure": "You trip over a bollard chasing it. The cake doesn't even look back.",
            "critical_failure": "You chase it into the duck pond. The cake floats. You don't. The couple are very sorry, and serve it anyway.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
            "deadly": "Chased a wedding cake into the duck pond",
        },
        {
            "label": "Reason with it",
            "description": "It's probably just got cold icing.",
            "critical_success": "You talk it down with a heartfelt speech about commitment. The cake weeps buttercream and gets back in the taxi. The groom later uses your speech.",
            "success": "The cake admits it was nervous. You give it a pep talk. It turns up at the venue on time.",
            "mild_success": "The cake agrees to come back, but only if it gets its own table and a name card.",
            "mild_failure": "The cake listens, nods and then runs off anyway. Classic cake.",
            "failure": "The cake gives you a lecture about freedom and leaves you on a bench, quite moved.",
            "critical_failure": "The cake convinces the couple not to get married either. Everyone blames you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Buy a replacement cake",
            "description": "Supermarket, fast. Nobody will notice.",
            "critical_success": "The supermarket cake is somehow better. The couple say it's the best thing about the day.",
            "success": "A decent stand-in. A bit squashed, but nobody minds after the speeches.",
            "mild_success": "It works, though it still has 'Happy Retirement Brenda' piped on top.",
            "mild_failure": "The supermarket only has a cake shaped like a caterpillar. The couple are polite about it.",
            "failure": "The original cake turns up halfway through the reception and starts a fight with the new one.",
            "critical_failure": "The runaway cake bursts in, crashes the first dance and steals the bride's mum's hat.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "social": "+S", "money": "-M"},
        },
        {
            "label": "Let it go",
            "description": "Everyone deserves a fresh start. Even sponge.",
            "critical_success": "The cake sends you a postcard from the coast, where it's opened a little tea room. You get free scones forever.",
            "success": "You wave goodbye. The wedding goes fine without it. Everyone has the cheese course instead.",
            "mild_success": "The couple are surprisingly fine about it, though the bride's mum gives you a look for the rest of the day.",
            "mild_failure": "You have to explain to the couple that their cake left them. It's awkward for everyone.",
            "failure": "The couple don't speak to you for a year. Your friend only mentions it every other day.",
            "critical_failure": "The story gets printed in the local paper: 'GUEST LETS CAKE ESCAPE'. People point at you in the street.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Bake a better one",
            "description": "You're a master baker. Let it run.",
            "conditions": {"experiences": ["master_baker"]},
            "critical_success": "You bake five tiers in the venue's kitchen in an hour. The runaway cake comes back just to see it, and asks for tips.",
            "success": "You whip up a new cake in the venue's kitchen. It stays exactly where you put it, and the couple are thrilled.",
            "mild_success": "Your new cake is lovely, though still warm, and the icing slides slowly towards the floor all evening.",
            "mild_failure": "Your new cake is superb, but it's still in the oven during the speeches. Everyone gets it with breakfast.",
            "failure": "Out of habit you add the lively yeast. The new cake runs off too.",
            "critical_failure": "The two cakes meet on the high street and elope. You're left holding a whisk.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "-M"},
        },
    ],
}
