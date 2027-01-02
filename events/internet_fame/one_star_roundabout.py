# One Star for the Roundabout

EVENT = {
    "id": "net_one_star_roundabout",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "title": "One Star for the Roundabout",
    "description": (
        "Stuck in traffic, you left a review of the town's big roundabout. One star. 'Too many exits, no clear leader, would not go round again.'\n\nIt has been liked forty thousand times. The roundabout's page has a new owner, a very serious man from the council, who has replied: 'We are looking into it.'"
    ),
    "options": [
        {
            "label": "Review the other roundabouts",
            "description": "Build a following. Be fair but firm.",
            "critical_success": "Your Roundabout Rankings get a book deal. The best roundabout in the country sends you a signed bollard.",
            "success": "You become the town's leading roundabout critic. People ask your opinion on junction layouts at parties.",
            "mild_success": "A few hundred people follow you for roundabout news. You admit that you enjoy it more than you should.",
            "mild_failure": "You review a mini-roundabout as 'barely trying' and the mini-roundabout fans send letters.",
            "failure": "You give the retail park roundabout five stars, and are accused of being paid off. You were not paid off.",
            "critical_failure": "You are spotted taking photographs at a junction at dawn. A local paper runs the headline 'Man Obsessed With Circles'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "+XS"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Meet the council man",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_accidental_mayor"}]},
                    "success": "He finds out you've been the mayor of Little Puddlecombe, population 38. He takes your notes very seriously and adds a sign.",
                    "failure": "He's heard about your mayoralty. 'Run your own roundabouts,' he says, on film. Puddlecombe hasn't got one.",
                }
            ],
            "description": "He wants a conversation. Bring a hat.",
            "critical_success": "He admits the roundabout was a mistake and names a new one after you. It is tiny and very good.",
            "success": "He takes your notes seriously and adds a sign. It reads 'Please Choose An Exit'. You feel heard.",
            "mild_success": "He gives you a tour of the roundabout. It is a long tour but the biscuits are decent.",
            "mild_failure": "He gives a twenty-minute talk on traffic flow. You nod at the right moments and learn nothing.",
            "failure": "The meeting is filmed. Your 'no clear leader' line is played back at you, slowly, by a man in a tie.",
            "critical_failure": "He presents you with a framed copy of your review and asks you to read it aloud to the full committee. Twice.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Delete it quietly",
            "description": "Nobody has to know it was you.",
            "critical_success": "The review vanishes, nobody notices and the roundabout page is eventually shut. A calm settles over the town.",
            "success": "It's gone before lunch and by the evening nobody remembers. You do feel a bit guilty about the roundabout.",
            "mild_success": "It's deleted, but screenshots live on. You get a few days of slightly worried glances.",
            "mild_failure": "Deleting it makes people suspicious. 'What are they hiding?' asks a forum of retired drivers.",
            "failure": "Your deleted review is printed in the paper and the roundabout's fans call you a coward.",
            "critical_failure": "The roundabout page announces 'Review Withdrawn In Shame' and pins it. It has more likes than your review did.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
        },
        {
            "label": "Make money from the fame",
            "key": "cash_in_on_the_fame",
            "description": "Forty thousand likes could be worth something.",
            "critical_success": "A sat-nav company pays you to be their voice for 'tricky junctions'. You are very sarcastic and the public loves it.",
            "success": "A local radio show pays you to rate roundabouts live on air each week. It is oddly lucrative.",
            "mild_success": "A garage offers you a little money to mention them in a video. You mention them. It's fine.",
            "mild_failure": "You pitch a roundabout calendar and the printer wants payment up front. You buy twelve photos and one pen.",
            "failure": "A sponsorship deal falls through because you called a sponsor's roundabout 'smug'. It was.",
            "critical_failure": "You sell the rights to your review to a company that quickly uses it to advertise a rival roundabout. You also owe them money for lawyers.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
