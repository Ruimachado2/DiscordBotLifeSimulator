# The nosy neighbour has opinions about your life.

EVENT = {
    "id": "cast_neighbour_report",
    "faction": "neighbours",
    "title": "The Street Newsletter",
    "description": (
        "This month's street newsletter has arrived. It is written, edited and "
        "photocopied by {neighbour}, and you are on the front page.\n\n"
        "The headline is about you. There is a photo of your bins."
    ),
    "conditions": {"cast": {"neighbour": "met"}},
    "weight": 2,
    "options": [
        {
            "label": "Write a letter to the editor",
            "description": "Set the record straight.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_feud",
                                "outcome": "win",
                                "option": "back_neighbour",
                            },
                        ],
                    },
                    "success": "{neighbour} remembers who stood by him over the lemon drizzle. Your letter goes on the front, with an apology.",
                    "failure": "Even your loyalty over the lemon drizzle doesn't save your spelling. {neighbour} prints it, corrected in red.",
                },
            ],
            "critical_success": "Your letter is so witty that {neighbour} prints it on the front page and gives you a monthly column. You're a local celebrity.",
            "success": "{neighbour} prints your letter and a small apology. The street is on your side.",
            "mild_success": "Your letter is printed, but on page nine, next to the lost cat adverts.",
            "mild_failure": "{neighbour} prints your letter with a reply three times longer than it.",
            "failure": "{neighbour} 'corrects' your spelling in red and prints it. Everyone reads the corrections.",
            "critical_failure": "{neighbour} prints your letter, your address, and a photo of you putting the bins out in your pants.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"neighbour": "+1"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}, "rep": {"neighbours": "-1"}},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Feed them juicy gossip",
            "description": "Give the paper a better story.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_gossip",
                                "outcome": "win",
                                "option": "trade_something_juicy",
                            },
                        ],
                    },
                    "success": "You pass on the one you got from number 14. {neighbour} has never had such fresh news, and your name goes at the top of the paper.",
                    "failure": "It's one from number 14, and {neighbour} can tell by the flour. Now everyone knows where you've been.",
                },
            ],
            "critical_success": "You make up a story about a celebrity moving into number 12. The street goes wild, {neighbour} adores you and nobody ever checks.",
            "success": "Your gossip makes the front page instead of you. {neighbour} thanks you warmly. You're now a trusted source.",
            "mild_success": "{neighbour} uses your gossip, but credits it to 'a source who puts their bins out late'.",
            "mild_failure": "Your gossip is about {neighbour}'s own sister. It does not go down well.",
            "failure": "The gossip turns out to be true and very awkward, and everyone knows it came from you.",
            "critical_failure": "Your made-up story spreads so fast the actual police come round to ask about the 'celebrity'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "sets": {"cast": {"neighbour": "+2"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-2"}, "rep": {"neighbours": "-1"}},
        },
        {
            "label": "Start a rival newsletter",
            "description": "Freedom of the press.",
            "critical_success": "Your newsletter, The Street Truth, outsells theirs ten to one. {neighbour} is furious and secretly subscribes.",
            "success": "Your newsletter is a hit. {neighbour} is livid. The street enjoys the press war very much.",
            "mild_success": "Your newsletter does fine. It's mostly crosswords. {neighbour} calls it 'a children's magazine'.",
            "mild_failure": "Only three people read your newsletter, and one of them is {neighbour}, taking notes.",
            "failure": "Your printer breaks on the first issue. {neighbour}'s next edition is called 'The Failed Newsletter'.",
            "critical_failure": "Your first issue has a typo in the street's name. You are a laughing stock in both newsletters.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "-2"}, "rep": {"neighbours": "-1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Laugh it off",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["demon_haunting"],
                        "cast": {
                            "neighbour": "met",
                        },
                    },
                    "success": "You laugh it off. The bigger story, on page two, is 'SMALL RED LODGER SEEN ON ROOF'.",
                    "failure": "Everyone at the shop has read it, and page two, about who you've got living with you.",
                },
            ],
            "description": "Any publicity is good publicity.",
            "critical_success": "You frame the front page and hang it in your hall. {neighbour} sees it through the window and is quietly touched.",
            "success": "You laugh about it with the neighbours. It's actually a decent photo of your bins.",
            "mild_success": "You laugh it off, mostly. You do start putting the bins out at 3am, though.",
            "mild_failure": "You try to laugh it off, but the photo bothers you more than you'd like.",
            "failure": "Everyone at the shop has read it. Someone asks you about your bins. You don't laugh.",
            "critical_failure": "The newsletter is picked up by the local paper. Your bins are now regionally famous.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
