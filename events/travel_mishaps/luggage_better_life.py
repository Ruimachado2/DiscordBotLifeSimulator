# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_luggage_better_life [travel_mishaps/after_travel_luggage_better_life.py]: send_it_a_heartfelt_message on a win (in 2 to 8 days)
#   after_travel_luggage_better_life_badly [travel_mishaps/after_travel_luggage_better_life_badly.py]: send_it_a_heartfelt_message on a loss (in 2 to 8 days)
# --- End of story links ---

# The Luggage Living Its Best Life

EVENT = {
    "id": "travel_luggage_better_life",
    "title": "Your Suitcase Is Having a Better Time",
    "description": (
        "The airline lost your suitcase two weeks ago. Since then it has "
        "been posting holiday photos online: a beach in the sun, a "
        "mountain sunset, a yacht party with some very fancy luggage.\n\n"
        "This morning it posted a selfie with a famous handbag. You're "
        "still wearing the same jumper."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Track it down",
            "description": "Follow the photos. Find your stuff.",
            "critical_success": "You find the suitcase on a beautiful island, join the party and have the holiday of your life. You go home together, best friends.",
            "success": "You find it in a hotel lobby and drag it home. Your clothes smell of sun cream and adventure.",
            "mild_success": "You get it back, minus your best shoes. It has given them away.",
            "mild_failure": "You arrive just as it sets off on a cruise. It waves from the deck.",
            "failure": "You spend all your money chasing it round three countries. It sends you a postcard.",
            "critical_failure": "You catch it, but it's joined a gang of luggage who rob you and leave you on a carousel.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Suitcase"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You find the suitcase on a beautiful island, join the party and have the holiday of your life. You go home together, on excellent terms.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_stranger_suitcase",
                                "option": "return_it_to_lost_property",
                                "outcome": "success",
                            }
                        ]
                    },
                    "success": "The purple suitcase's owner, a magician, does one card trick and there it is, in a hotel lobby. Your clothes smell of adventure.",
                    "failure": "You chase it round three countries. The magician did warn you, with a card trick, that luggage talks.",
                },
            ],
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+L", "money": "-M"},
            "critical_failure_effects": {"money": -180, "stress": 25},
        },
        {
            "label": "Unfollow it",
            "description": "You don't need this in your life.",
            "critical_success": "Free of jealousy, you buy new clothes, discover a style that really suits you and get lots of compliments.",
            "success": "You stop looking at its photos. Life is calmer. You buy a new jumper.",
            "mild_success": "You unfollow it, but sometimes you peek. It's in Rome now.",
            "mild_failure": "It follows you back and comments 'miss me?' on every photo you post.",
            "failure": "It tags you in its photos. Everyone thinks you're on holiday and asks why you weren't at work.",
            "critical_failure": "It blocks YOU first and tells all your friends you were a terrible owner.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "It tags you in its photos. Everyone thinks you're on holiday and asks why you didn't send a postcard.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "money_lost": {"success": "-S", "critical_success": "-S"},
        },
        {
            "label": "Become its manager",
            "description": "It has followers. Make money from it.",
            "critical_success": "The suitcase becomes the world's biggest luggage influencer. You manage its career and are very rich.",
            "success": "Sponsored posts roll in. The suitcase agrees to give you a cut, and the posts keep coming.",
            "mild_success": "You make a little money from a sun cream advert, though the suitcase wants creative control.",
            "mild_failure": "The suitcase signs with a more famous manager, a designer rucksack.",
            "failure": "The suitcase complains angrily online about 'bad owners'. You are the bad owner.",
            "critical_failure": "The suitcase's fans find out where you live and send you hundreds of empty suitcases.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S", "stress": "+S"},
            "sets": {"income": "+2"},
        },
        {
            "label": "Send it a heartfelt message",
            "description": "Ask it to come home. You miss it.",
            "critical_success": "The suitcase comes home that very day, full of souvenirs for you. It's the nicest thing anyone has ever done.",
            "success": "The suitcase replies 'I miss you too' and arrives on your doorstep a week later.",
            "mild_success": "It replies that it needs 'some time', but sends you your toothbrush.",
            "mild_failure": "It reads the message and doesn't reply. You can see that it has read it.",
            "failure": "It replies, 'It's not you, it's me'. Then it blocks you.",
            "critical_failure": "It reads your message out on a live stream to millions. They laugh.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "critical_failure_effects": {"happiness": -30},
        },
    ],
}
