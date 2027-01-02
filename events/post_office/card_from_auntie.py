# A Card With Something In It

EVENT = {
    "id": "post_card_from_auntie",
    "stages": ["teen", "young_adult"],
    "title": "A Card With Something In It",
    "description": "A birthday card has arrived, months away from your birthday, from an Auntie that nobody can remember. It feels suspiciously thick.",
    "options": [
        {
            "label": "Rip it open",
            "description": "Manners can wait.",
            "critical_success": "Notes flutter everywhere. It's years of missed birthdays at once, and she's sorry.",
            "success": "A crisp note and a picture of a badger. Lovely.",
            "mild_success": "A voucher for a shop that closed some time ago, and one coin.",
            "mild_failure": "You tear the card in half, and whatever was inside with it.",
            "failure": "It's glitter. All of it. For ever.",
            "critical_failure": "It's an invoice for all the thank-you letters you never wrote.",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+S",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Write a thank-you first",
            "description": "Before opening it. She'd want that.",
            "critical_success": "Your manners are so unusual that a second, fatter envelope arrives straight away.",
            "success": "You write, you open, you find money and a clear conscience.",
            "mild_success": "You write it, then lose it.",
            "mild_failure": "You thank her for the wrong present.",
            "failure": "You misspell 'Auntie' and she notices, somehow.",
            "critical_failure": "She takes your note as an invitation to stay for a fortnight and eats nearly all your food.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+S",
                "intelligence": "+XS",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Save it for your actual birthday",
            "description": "Willpower.",
            "critical_success": "You become famous for your patience. You feel so good that you could do anything.",
            "success": "It sits on the shelf, promising. The waiting is half the joy.",
            "mild_success": "You hold it to the light every evening.",
            "mild_failure": "You forget where you put it.",
            "failure": "You open it at two in the morning and cry a bit.",
            "critical_failure": "The envelope goes out with the recycling, and you chase the lorry for a mile in your socks.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "happiness": "+M",
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
        },
    ],
}
