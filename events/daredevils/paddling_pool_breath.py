# A breath-holding contest in a children's paddling pool, in the middle of a heatwave.

EVENT = {
    "id": "dare_paddling_pool_breath",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Holding Your Breath in Eight Inches of Water",
    "description": (
        "It's thirty degrees and the neighbour's children have left their paddling pool out. A "
        "contest has started: who can hold their breath under the water the longest? The pool is "
        "eight inches deep. It has a dolphin on it. The dolphin is judging you.\n\n"
        "A small boy is holding the stopwatch and has never been so serious."
    ),
    "options": [
        {
            "label": "Face down, no fear",
            "description": "It's only eight inches.",
            "critical_success": "You stay down for ninety seconds. The boy declares you a legend and the dolphin gets a sticker in your honour.",
            "success": "A good, long breath-hold. You come up dripping, victorious and slightly out of it.",
            "mild_success": "You last forty seconds and then burst up laughing. That counts as second place.",
            "mild_failure": "A fish-shaped toy floats up your nose and ends your run at ten seconds.",
            "failure": "You inhale a bit of pool and cough for ten minutes. The boy writes down your time anyway.",
            "critical_failure": "You come up so fast that you hit your head on the garden hose and the pool tips over. Everyone gets soaked, including the dolphin.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_gills"]},
                    "success": "You have gills. Nobody asks and you don't bring it up. You surface eventually, mostly out of boredom, victorious.",
                    "critical_success": "You stay down until teatime. The boy declares you a legend and the dolphin gets a sticker in your honour.",
                    "failure": "The chlorine goes straight up your gills and you cough for ten minutes. The boy writes down your time anyway.",
                },
            ],
        },
        {
            "label": "Practise in secret first",
            "description": "No point entering without a plan.",
            "critical_success": "You work out a perfect routine and discover a breathing method that also calms you down.",
            "success": "A few quiet attempts in the bath leave you ready to win.",
            "mild_success": "You improve a bit. The bath is now slightly less full.",
            "mild_failure": "You practise so long the neighbours think you've fallen asleep in there.",
            "failure": "You get bored, drift into a nap and wake up cold and wrinkly.",
            "critical_failure": "You flood the bathroom. The ceiling below comes down, and the plasterer wants paying.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Cheat with a snorkel",
            "conduct": "shifty",
            "description": "It's not mentioned in the rules.",
            "critical_success": "Nobody notices and you win the trophy, which is a plastic spade. The boy says it's the best day of his life.",
            "success": "You use the snorkel and win. It's the most sneaky victory of the summer.",
            "mild_success": "The snorkel is spotted but ruled legal by the boy, who doesn't know any better.",
            "mild_failure": "The snorkel is spotted and you are named and shamed by a child in swimming trunks.",
            "failure": "The snorkel fills with water and you spend a long time trying to blow it out.",
            "critical_failure": "You are disqualified, banned from the pool and told by the boy's mother to leave through the side gate.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+XS"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -20, "happiness": -15},
        },
        {
            "label": "Sit on the edge with a lemonade",
            "description": "Cheer from the side.",
            "critical_success": "Your cheering is so good the boy's mum brings you a second lemonade and an invitation to the next barbecue.",
            "success": "A lovely, cool afternoon. Everyone is happy and nobody drowns.",
            "mild_success": "The lemonade is warm, but the company is good.",
            "mild_failure": "A bucket of water finds you during a wild moment of the match.",
            "failure": "You are recruited as referee and drenched by every competitor in turn.",
            "critical_failure": "The dolphin pool collapses and everyone, including you, ends up in the flower bed.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
        },
    ],
}
