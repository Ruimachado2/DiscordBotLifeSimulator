# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_cow_returns [pets_and_animals/cow_returns.py]: make_conversation on a win (in 4 to 12 days)
# --- End of story links ---

# The Cow on the Bus

EVENT = {
    "id": "pet_cow_on_the_bus",
    "title": "There's a Cow on the Bus",
    "description": (
        "Your bus stops at a lonely farm and a cow gets on. It taps a bus "
        "pass on the reader, walks down the aisle and sits next to you. "
        "Nobody else seems to think this is odd.\n\n"
        "It's eating your sandwich. It's looking at you as if you should "
        "say something."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Make conversation",
            "description": "Ask about the weather. Cows love weather.",
            "critical_success": "The cow is brilliant company. You talk all the way into town and she gives you excellent life advice and her phone number.",
            "success": "A pleasant chat about grass and rain. The cow gets off at the shopping centre and waves goodbye.",
            "mild_success": "The cow listens politely, then falls asleep on your shoulder. Warm, at least.",
            "mild_failure": "The cow only says 'moo' and seems disappointed with you.",
            "failure": "The cow takes offence at something you said and sits on your bag.",
            "critical_failure": "You accidentally insult the cow's mum. The whole bus turns against you. You're asked to get off.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Ask for your sandwich back",
            "description": "That was cheese and pickle. You were looking forward to it.",
            "critical_success": "The cow says sorry, gives you the sandwich back and buys you a milkshake at the next stop. It's a bit odd to drink cow's milk with her, but delicious.",
            "success": "The cow hands you back the sandwich with a slightly guilty look. Most of it is still there.",
            "mild_success": "You get half back. The cow keeps the pickle.",
            "mild_failure": "The cow finishes the sandwich while making eye contact.",
            "failure": "The cow eats your sandwich, then your shopping list, then your bus pass.",
            "critical_failure": "The cow headbutts you down the aisle. The driver says 'that's Daisy, she's always like that'.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Follow it off the bus",
            "description": "Where is a cow going on a Tuesday?",
            "critical_success": "The cow takes you to a secret cow café where you have the best milkshake of your life. You become a regular.",
            "success": "The cow leads you to a lovely farm shop. You buy some cheese and feel strangely at peace.",
            "mild_success": "You lose the cow in the shopping centre but find a really good pair of trainers.",
            "mild_failure": "The cow notices you following and reports you to a security guard.",
            "failure": "You follow the cow into a field and get chased by a very territorial bull.",
            "critical_failure": "You follow the cow into a field. The bull is waiting. It has been waiting for years.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Followed a cow off the number 42 and met her husband",
            "money_lost": {"success": "-XS"},
        },
        {
            "label": "Film it for the internet",
            "description": "Nobody will believe you otherwise.",
            "critical_success": "Your video of the cow on the bus is watched all over the world. You get a million followers and the cow gets her own clothing range.",
            "success": "The video gets lots of views. Everyone in town knows who you are now.",
            "mild_success": "A few hundred likes. One of them is from the cow.",
            "mild_failure": "The video is blurry. Everyone says it's a man in a costume.",
            "failure": "The cow sees you filming and eats your phone.",
            "critical_failure": "Everyone watches the cow's video of YOU instead. It is called 'Rude Person On Bus'.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"flags": ["mood_viral"]},
        },
    ],
}
