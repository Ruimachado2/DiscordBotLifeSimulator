# A Lifetime Supply of Spoons

EVENT = {
    "id": "money_lifetime_supply",
    "weight": 0.5,
    "once": True,
    "title": "A Lifetime Supply of Spoons",
    "description": (
        "You entered a competition on the back of a cereal box years ago "
        "and completely forgot about it. This morning a lorry pulls up "
        "outside your home.\n\n"
        "You have won a lifetime supply of left-handed decorative spoons. "
        "That's 80,000 spoons. They are being unloaded onto your lawn as "
        "we speak."
    ),
    "options": [
        {
            "label": "Sell them online",
            "description": "Someone out there needs a spoon.",
            "critical_success": (
                "A museum of cutlery buys the lot for its new 'Left-Handed Wing' and pays a magnificent sum. They even send a lorry to take them away."
            ),
            "success": (
                "It turns out left-handed decorative spoons are a niche "
                "collector's item. A spoon enthusiast in another country "
                "buys 5,000 of them and calls you 'a hero of cutlery'."
            ),
            "mild_success": (
                "A craft shop buys 300 spoons to make wind chimes. "
                "Profitable, but the other 79,700 are still on your lawn."
            ),
            "mild_failure": (
                "You sell one spoon for 1p and the postage costs you a fiver. "
                "The buyer's review says: 'Spoon as described. Too left- "
                "handed.'"
            ),
            "failure": (
                "You list one spoon. Nobody buys it. You list a thousand "
                "spoons. A buyer sends you 2,000 more spoons by mistake. "
                "The lawn is now mostly spoon."
            ),
            "critical_failure": (
                "Your listings get you reported for running a spoon cartel. "
                "The police seize your laptop and leave the spoons. Every "
                "single one."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "critical_success_effects": {"money": 1200},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Build a spoon fortress",
            "description": "Your home is a castle. Of spoons.",
            "critical_success": (
                "The fortress is declared a national monument. A minor royal "
                "cuts the ribbon with a spoon and the gift shop sells out by "
                "lunchtime."
            ),
            "success": (
                "Your gleaming spoon fortress becomes a tourist attraction. "
                "Coaches arrive. You charge admission and sell spoon-shaped "
                "postcards."
            ),
            "mild_success": (
                "The fortress is magnificent but has no door. Tourists "
                "photograph it from the street while you climb in through a "
                "gap at the back."
            ),
            "mild_failure": (
                "Halfway through, the fortress collapses with the sound of "
                "the world's biggest cutlery drawer. The neighbours file a "
                "noise complaint."
            ),
            "failure": (
                "On a sunny afternoon the fortress focuses sunlight like a "
                "giant mirror and sets fire to your neighbour's hedge. He "
                "has not spoken to you since. Except to say 'spoons'."
            ),
            "deadly": "Sat out a thunderstorm inside a fortress made of spoons",
            "critical_failure": (
                "A thunderstorm turns your fortress into the largest lightning rod in the county, with you in the middle of it. The spoons survive beautifully. They're now very shiny."
            ),
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+L", "money": "+XS", "social": "+S"},
            "standing": {"failure": {"neighbours": "-2"}, "mild_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Become a spoon musician",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_spoon_war"}]},
                    "success": "SoupLord plays second spoons. 'The Cutlery Chaos' sells out its first gig and nobody mentions anybody's grip. Much.",
                    "failure": "SoupLord turns up to the rehearsal, and says you still hold them like a medieval peasant. The entire street signs a petition.",
                }
            ],
            "description": "80,000 spoons. One orchestra.",
            "critical_success": (
                "The Cutlery Chaos headlines a festival. Thirty thousand fans "
                "bang spoons in unison and the noise is recorded as a minor "
                "earthquake."
            ),
            "success": (
                "You master spoon percussion and form 'The Cutlery Chaos'. "
                "Your first gig sells out and someone throws a fork on stage "
                "in tribute."
            ),
            "mild_success": (
                "You get one gig, at a care home. The audience loves it, "
                "though half of them think you've come to fix the dishwasher."
            ),
            "mild_failure": (
                "Your first gig is cut short when the landlord confiscates "
                "your spoons. The audience claps, mostly with relief."
            ),
            "failure": (
                "You practise for 14 hours straight. The entire street signs "
                "a petition. The neighbour's cat moves away. Your rhythm is still, "
                "objectively, terrible."
            ),
            "critical_failure": (
                "A spoon flies out of your hand mid-solo and knocks the pint "
                "out of a bouncer's hand. You are thrown out of your own gig, "
                "still rattling."
            ),
            "checks": {"happiness": 1, "social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "money_gained": {"success": "+S", "critical_success": "+M"},
            "standing": {"failure": {"neighbours": "-2"}},
        },
        {
            "label": "Demand they take them back",
            "description": "You never asked for this.",
            "critical_success": (
                "The cereal company sends a crane, takes every spoon and "
                "gives you free cereal for life as an apology. You have never "
                "needed a spoon more."
            ),
            "success": (
                "The cereal company apologises and swaps your prize for a "
                "cash voucher and a single, very nice spoon. Peace returns."
            ),
            "mild_success": (
                "They take back 79,000 spoons and leave 1,000 'as a goodwill "
                "gesture'. You now have a spoon for every occasion and "
                "several for none."
            ),
            "mild_failure": (
                "They promise to collect the spoons, eventually. A lorry "
                "turns up eight months later and takes your garden furniture "
                "by mistake."
            ),
            "failure": (
                "They agree to take back the spoons but not the 'lifetime' "
                "part. Every month for the rest of your life, a lorry will "
                "arrive with 80,000 more."
            ),
            "critical_failure": (
                "The company sues you for breach of prize. You lose, keep the "
                "spoons, and are ordered to host the company mascot, a giant "
                "cereal bee, every weekend."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+XS", "stress": "-M"},
        },
    ],
}
