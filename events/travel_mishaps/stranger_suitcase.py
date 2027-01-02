# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   travel_badger_acorns [travel_mishaps/badger_lodger.py]: investigate_the_purring on a win (in 8 to 20 days)
# --- End of story links ---

# The Stranger's Suitcase

EVENT = {
    "id": "travel_stranger_suitcase",
    "title": "The Stranger's Suitcase",
    "description": (
        "The airline has lost your luggage. To make up for it, they "
        "hand you someone else's: a purple suitcase covered in stickers "
        "that say 'DO NOT FEED'.\n\n"
        "Inside are 40 identical tweed waistcoats, a rubber chicken, a "
        "map labelled 'THE PLAN', and something that is gently purring."
    ),
    "options": [
        {
            "label": "Wear the waistcoats",
            "description": "All 40. At once. It's cold out.",
            "critical_success": "Forty waistcoats, one glorious shape. A fashion house pays you to open its show, and you waddle down the catwalk while everyone stands and claps.",
            "success": "You waddle through the city like a magnificent tweed onion. A fashion scout signs you on the spot. Wearing lots of tweed is now in fashion.",
            "mild_success": "You look amazing but can't sit down. You stand all day, and a tourist drops a few coins at your feet, thinking you're a statue.",
            "mild_failure": "You reach a café but can't fit in a chair. You eat your sandwich standing up while everyone watches.",
            "failure": "You cannot bend your arms or fit through doors. You spend the afternoon wedged in a revolving door while tourists take photos.",
            "critical_failure": "You overheat in all the waistcoats, faint on a bridge and go over the side. So much wool drinks up half the river, and you go down with it.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "+XS"},
            "deadly": "Overheated in eleven borrowed waistcoats",
        },
        {
            "label": "Follow 'THE PLAN'",
            "description": "Someone had a plan. Might as well finish it.",
            "critical_success": "The plan leads to a secret bakery with a croissant so perfect you cry. The baker gives you a lifetime membership card.",
            "success": "The plan leads to a bakery where you whisper 'the chicken flies at noon' and receive the world's finest croissant. Worth it.",
            "mild_success": "The plan leads to the bakery, but at 12:05. The croissants are gone. You get a slightly stale bun and a wink from someone who knows.",
            "mild_failure": "The plan leads to a car park. There's nothing there but a pigeon who seems to have been expecting you.",
            "failure": "The plan was a treasure hunt for a bride's party. You are now a bridesmaid for a woman named Philippa. The dress is tweed.",
            "critical_failure": "The plan was for a bank robbery. You're halfway through the vault door holding the rubber chicken before you realise. You run.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+L"},
        },
        {
            "label": "Investigate the purring",
            "description": "Carefully. Very carefully.",
            "critical_success": "It's a tiny, polite badger who turns out to be a professional cleaner. Your room sparkles. It accepts payment only in worms.",
            "success": "It's a very small, very polite badger. It moves in with you, pays its way in acorns and keeps your room spotless.",
            "mild_success": "It's a polite badger, and it does the washing-up, but it snores. Loudly. All night. You love it anyway.",
            "mild_failure": "It's a grumpy badger. It doesn't attack you, but it follows you round the airport hissing at anyone who comes near.",
            "failure": "It's a very small, very rude badger. It eats your passport, your boarding pass, and your faith in airlines.",
            "critical_failure": "It's a badger that eats your passport, your boarding pass and your shoes. You go through customs barefoot, carrying it.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Return it to lost property",
            "conduct": "honest",
            "description": "Do the honest thing.",
            "critical_success": "The owner, a retired magician, rewards you with cash, a wand, and your own lost suitcase, which they pull out of your ear.",
            "success": "The suitcase's owner, a retired magician, rewards you with a cash prize and a single unsettling card trick.",
            "mild_success": "The owner rewards you with a little cash and the rubber chicken. It's very definitely the same rubber chicken.",
            "mild_failure": "Lost property thanks you and gives you a voucher for 10% off airline sandwiches. Your own case is still missing.",
            "failure": "Lost property gives you a different suitcase. This one is full of sand and a single angry crab.",
            "critical_failure": "Lost property accuses you of stealing the suitcase. You spend six hours answering questions about the rubber chicken.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
        },
    ],
}
