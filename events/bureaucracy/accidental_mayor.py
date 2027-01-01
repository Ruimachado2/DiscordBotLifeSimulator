# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_mayor_recall [bureaucracy/puddlecombe_calls.py]: any option except resign_immediately on a win (in 7 to 18 days)
# --- End of story links ---

# Mayor by Mistake

EVENT = {
    "id": "admin_accidental_mayor",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 0.5,
    "title": "Mayor by Mistake",
    "description": (
        "You stopped in the village of Little Puddlecombe (population 38) "
        "to ask for directions. Somehow you wrote your name on the wrong "
        "clipboard.\n\n"
        "The next morning, a brass band wakes you up. You have won the "
        "mayoral election with 37 votes. The 38th was the previous mayor, "
        "a goat named Bramble, who is not taking it well."
    ),
    "options": [
        {
            "label": "Declare a village holiday",
            "description": "Your first act: fun, mandatory.",
            "critical_success": (
                "Puddlecombe Day is so good it becomes a national holiday. "
                "The cheese race is on television and the square gets a "
                "statue of you, made of cheese."
            ),
            "success": (
                "'Puddlecombe Day' is a roaring success. There's a cheese "
                "race, a tug of war and a parade of tractors. The villagers "
                "carve your face into a giant marrow."
            ),
            "mild_success": (
                "The holiday is a hit, though the tractor parade takes nine "
                "hours and blocks the only road. Everyone enjoys it, "
                "eventually."
            ),
            "mild_failure": (
                "Half the village forgets it's a holiday and the other half "
                "forgets to go home. The cheese race is won by a dog."
            ),
            "failure": (
                "Everyone takes the day off, including the man who runs the "
                "only bridge. The village is cut off for a week and has to "
                "live entirely on jam."
            ),
            "critical_failure": (
                "The cheese race starts a cheese avalanche. You are at the bottom of the hill, in the chain of office, waving. The village now marks the day as 'the Rolling' and leaves crackers."
            ),
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+L"},
            "sets": {"rep": {"neighbours": "+1"}},
            "deadly": "Flattened by the ceremonial cheese",
        },
        {
            "label": "Fix the village finances",
            "description": "The budget is a shoebox of buttons.",
            "critical_success": (
                "Under the buttons you also find a rare stamp and a heap of gold coins in the duck pond. Little Puddlecombe becomes the richest village in the county and votes its accidental mayor an enormous thank-you payment."
            ),
            "success": (
                "You discover the village is secretly sitting on a fortune "
                "in antique buttons. You sell them, fix the roads and "
                "become a beloved financial genius."
            ),
            "mild_success": (
                "You balance the budget, but only by selling the village's "
                "beloved weathervane. The villagers forgive you, slowly."
            ),
            "mild_failure": (
                "You lose a few buttons down the back of the council sofa. "
                "The budget is slightly short and people mutter in the post "
                "office."
            ),
            "failure": (
                "You accidentally spend the entire annual budget on a "
                "single very large bell. It is too heavy to hang. It sits "
                "in the square and the villagers call it 'Your Mistake'."
            ),
            "critical_failure": (
                "You put the whole budget into a scheme run by Bramble the "
                "goat. Bramble eats the paperwork, then the buttons."
            ),
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 2000},
            "effects": {"intelligence": "+M", "money": "+S", "stress": "+S"},
            "sets": {"rep": {"council": "+2"}},
        },
        {
            "label": "Make peace with Bramble",
            "description": "Every great leader needs the goat vote.",
            "critical_success": (
                "Bramble becomes your most loyal adviser. Together you win "
                "the next election by 38 votes to none, one of them a hoof "
                "print."
            ),
            "success": (
                "You share an apple with Bramble and appoint him Deputy "
                "Mayor. The village approves. Bramble turns out to be a "
                "surprisingly effective negotiator."
            ),
            "mild_success": (
                "Bramble agrees to a truce, but insists on co-signing every "
                "new law with a hoof print and eating the spare copies."
            ),
            "mild_failure": (
                "Bramble accepts the apple, then headbutts you into the duck "
                "pond. The villagers politely pretend not to have seen."
            ),
            "failure": (
                "Bramble eats your sash, your speech and the mayoral "
                "chain, then stages a coup. You are overthrown by a goat "
                "and banished to the next village."
            ),
            "critical_failure": (
                "Bramble rallies the sheep, two ducks and the vicar against "
                "you. You are overthrown and spend the night hiding in the "
                "bell tower."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Resign immediately",
            "description": "You only wanted directions.",
            "critical_success": (
                "Your resignation speech is so moving that the village names "
                "a bench after you. You leave with cake, directions and a "
                "lifetime supply of jam."
            ),
            "success": (
                "You hand back the keys and the village gives you a "
                "farewell cake. They also, finally, give you directions."
            ),
            "mild_success": (
                "They accept your resignation, but their directions lead you "
                "back into Little Puddlecombe three times before you escape."
            ),
            "mild_failure": (
                "Your resignation letter is lost in the post. The post office "
                "is run by Bramble the goat. You're mayor until at least "
                "Tuesday."
            ),
            "failure": (
                "Village rules state a mayor may only resign by winning a "
                "duel against the town crier. He is 92 and undefeated. You "
                "are still mayor and now also have a bruise."
            ),
            "critical_failure": (
                "The 92-year-old town crier beats you in the duel in under a "
                "minute. You remain mayor for life, and your first official "
                "act is a plaster."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "sets": {"rep": {"council": "-1"}},
        },
    ],
}
