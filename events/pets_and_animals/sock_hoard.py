# The Sock Hoard

EVENT = {
    "id": "pet_sock_hoard",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Sock Hoard",
    "description": "You have been missing socks for months. Today you find out why. Behind the sofa, {pet} has built a nest of seventy-one socks, none of them matching and one of them very much yours.\n\n{pet} sits on top of the pile, looking like a tiny, furry dragon guarding treasure.",
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Reclaim your socks",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "{pet} sees this as the start of a war and hides every sock you own. You wear sandals to the shops.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_sock_thief",
                                "option": "leave_a_thank_you_note",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "You gather the socks. The Sock Collector must disapprove of hoarding, because by morning they're all paired on your bed.",
                    "failure": "The hoard was sorted by colour, neatly, with a note: 'Not my work.' You find one sock.",
                },
            ],
            "description": "Take back what is yours.",
            "critical_success": "{pet} lets you take the lot and even helps to pair them. You end up with a drawer in perfect order for the first time ever.",
            "success": "You gather the socks while {pet} sulks. You find nine matching pairs.",
            "mild_success": "You get most of them back, though {pet} keeps the one with a hole as a trophy.",
            "mild_failure": "{pet} guards the pile with a low rumble. You take four socks and a small scratch.",
            "failure": "{pet} moves the whole hoard while you look away. You find only a single sock, in the bread bin.",
            "critical_failure": "{pet} sees this as the start of a war and hides every sock you own. You go to work in sandals.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Add to the hoard",
            "description": "Help the building work.",
            "critical_success": "{pet} is so touched by the gift that they follow you from room to room for the rest of the day.",
            "success": "You donate three odd socks and {pet} purrs, or does the nearest thing.",
            "mild_success": "{pet} accepts the donation but moves it to a worse part of the pile.",
            "mild_failure": "{pet} sniffs your gift and looks at you like you have failed an exam.",
            "failure": "The sock you add turns out to be the one you were wearing. You are now one sock short.",
            "critical_failure": "{pet} decides the gift means you are nesting too and tries to bring you more socks every night.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
        },
        {
            "label": "Sell the idea on the internet",
            "key": "sell_the_idea_online",
            "description": "A sock collection chosen by a pet.",
            "critical_success": "You sell bundles of old socks 'chosen by a pet'. Everyone shares it online and you sell out. A magazine asks for an interview.",
            "success": "A few people want a mystery sock bundle at a fair price. You are briefly a retailer.",
            "mild_success": "You sell a couple of bundles for pocket money and a very odd review.",
            "mild_failure": "A buyer asks for the socks to be washed. You say that would spoil them.",
            "failure": "Nobody buys a single sock, but five people ask if they are your socks.",
            "critical_failure": "A buyer sends back a very angry review about the fur. It has your name on.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Buy a lot more socks",
            "description": "Peace through supply.",
            "critical_success": "You buy a pack so huge that {pet} loses interest. It is the most peaceful month ever.",
            "success": "A fresh pack of socks sorts the problem. {pet} has a new project and you have warm feet.",
            "mild_success": "The new socks go into the hoard in a day. Still, a quiet day.",
            "mild_failure": "The new socks are the wrong colour and {pet} has opinions.",
            "failure": "The socks vanish within the hour and you are poorer for it.",
            "critical_failure": "{pet} takes the entire multipack and hides it somewhere you will find only in spring.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
    ],
}
