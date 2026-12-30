# The Same Library Book

EVENT = {
    "id": "date_library_same_book",
    "stages": ["teen", "young_adult"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "The Same Library Book",
    "description": "You reach for the only copy of a book about lighthouses, and so does somebody else. The librarian watches over her glasses.",
    "options": [
        {
            "label": "Read it together",
            "description": "One book, two chairs.",
            "critical_success": "You read the last page aloud in turns and both go quiet. By closing time you're holding hands behind the atlas shelf.",
            "success": "You share a table all afternoon and argue about foghorns. You're seeing each other by teatime.",
            "mild_success": "They read much faster than you, but wait at every page. You agree to meet again, and keep agreeing.",
            "mild_failure": "You both reach to turn the page and tear it. They go home looking upset.",
            "failure": "They read faster, turn the page and keep turning. You never catch up.",
            "critical_failure": "You laugh so loudly that you're both asked to leave, and they blame you all the way to the door.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
        },
        {
            "label": "Let them borrow it first",
            "description": "Patience is attractive.",
            "critical_success": "They return it early with a pressed flower inside and a note saying thank you. You feel marvellous all week.",
            "success": "They bring it back on time and tell you the best bits without spoiling the end.",
            "mild_success": "They bring it back with a biscuit crumb on page ten and an apology.",
            "mild_failure": "They renew it. Twice.",
            "failure": "They take it on holiday and it comes back swollen with seawater.",
            "critical_failure": "The book is never seen again, and somehow the fine is addressed to your house.",
            "money_lost": {
                "critical_failure": "-XS",
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Quote a poem at them",
            "description": "Something about the sea.",
            "critical_success": "They finish the verse for you. The librarian dabs her eyes, and the two of you leave as a couple.",
            "success": "They are properly impressed and ask you to the pier on Saturday. After that you're together.",
            "mild_success": "You forget the middle, so they make one up. It's better, and you start seeing each other.",
            "mild_failure": "The only lines you remember are about a man from Leeds.",
            "failure": "You get the sea wrong. They point it out gently and leave.",
            "critical_failure": "The librarian shushes you so hard that your bookmark flies out. They pretend not to know you.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Race to the desk",
            "description": "First stamp wins.",
            "critical_success": "You win by a full shelf and do a lap of the returns trolley.",
            "success": "You get there first. Victory smells of ink pad.",
            "mild_success": "You get there first, but your library card is at home and you have to borrow the pencil.",
            "mild_failure": "You tie, and the librarian keeps the book.",
            "failure": "You trip over a beanbag. They stroll past.",
            "critical_failure": "You knock over the large print section in alphabetical order.",
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
        },
    ],
}
