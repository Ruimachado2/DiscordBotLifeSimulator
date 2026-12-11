# Blind Date with a Badger

EVENT = {
    "id": "date_mascot_blind_date",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Blind Date with a Badger",
    "description": (
        "Your friend set you up on a blind date and said they were "
        "'a bit of a character'. They arrive in a full, two-metre foam "
        "badger costume: Kevin, mascot of the local football club.\n\n"
        "They say they came straight from the match. They do not take the "
        "head off. They order soup."
    ),
    "options": [
        {
            "label": "Go along with it",
            "description": "Treat Kevin like any other date.",
            "success": "Kevin is hilarious, kind, and does a celebratory dance every time you laugh. You get free season tickets for life.",
            "failure": "Kevin tries the soup through the mouth hole. The costume absorbs all of it. The restaurant smells of tomato and wet badger for weeks.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Demand to see their face",
            "description": "Who is in the badger?",
            "success": "The head comes off to reveal a perfectly nice person who is very relieved to finally breathe. You laugh about it all night.",
            "failure": "Inside the badger head is a smaller badger head. And inside that, another. You leave before the fifth one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"}
        },
        {
            "label": "Show up as a mascot too",
            "description": "Nip home and fetch your old penguin suit.",
            "success": "Kevin falls in love on the spot. Your penguin-badger romance is broadcast on the stadium screen at half time. The whole crowd cheers.",
            "failure": "A rival club spots the penguin and assumes you're their mascot defecting. A very slow, very fluffy chase ensues across town.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+L"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Take Kevin to a fancy dinner",
            "description": "The posh place. Make it weird for everyone.",
            "success": "The maître d' assumes Kevin is an eccentric millionaire. You get the best table, free champagne and a photo on the wall.",
            "failure": "Kevin's tail knocks over a tower of profiteroles. The bill is enormous and nobody believes the badger's card is real.",
            "conditions": {"money": {"min": 50}},
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "-M"}
        }
    ]
}
