# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_reginald_at_large [time_travel/reginald_registers.py]: rent_him_the_spare_room on a win (in 10 to 25 days)
# --- End of story links ---

# The Gentleman From 1887

EVENT = {
    "id": "time_victorian_lodger",
    "stages": ["young_adult", "adult"],
    "weight": 0.6,
    "once": True,
    "title": "The Gentleman From 1887",
    "description": "A gentleman in a top hat steps out of your airing cupboard, blinks at the lightbulb and declares it \"witchcraft of the very worst kind\".\n\nHis name is Sir Reginald Plumptre-Hastings, he's from 1887, and he'd like his breakfast. Kippers, he says. And a newspaper with no pictures.",
    "options": [
        {
            "label": "Show him the modern world",
            "description": "Start with the toaster. Work up to the internet.",
            "critical_success": "Sir Reginald falls in love with the future, gets a phone and becomes a very popular influencer called 'Reggie1887'.",
            "success": "He's amazed by everything, especially crisps. He goes home a changed man, with a multipack.",
            "mild_success": "He likes the toaster but is horrified by trainers. He spends an hour lecturing you about laces.",
            "mild_failure": "He sees the TV and tries to challenge the newsreader to a duel.",
            "failure": "He gets on a bus and has to be talked down by the driver.",
            "critical_failure": "He discovers online shopping and buys 400 kippers on your account before you can stop him.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mus_volunteer"]},
                    "success": "You start him gently at the museum, where he dusts things properly and then discovers crisps in the vending machine.",
                    "failure": "You start at the museum. He climbs into the Victorian kitchen and won't come out.",
                }
            ],
        },
        {
            "label": "Push him back into the cupboard",
            "description": "Firmly but politely.",
            "critical_success": "He goes back with a bow. A week later you find a Victorian banknote in your airing cupboard with 'For your trouble' written on it.",
            "success": "He makes an annoyed noise, but goes. The cupboard is just a cupboard again.",
            "mild_success": "He goes, but leaves his hat. It's a very nice hat.",
            "mild_failure": "He goes, but takes your towels and replaces them with very scratchy Victorian ones.",
            "failure": "He comes back out every morning, complaining about the draught.",
            "critical_failure": "He goes back, and your entire airing cupboard is now in 1887. So are your pants.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Rent him the spare room",
            "description": "Or the box room, or the landing. He did mention he had gold.",
            "critical_success": "He pays in gold sovereigns, which turn out to be worth a fortune today. Best lodger ever.",
            "success": "He's a decent lodger who pays in odd coins and is up at 5 a.m. polishing his boots. The rent is good money.",
            "mild_success": "He pays, but insists on having the fire lit all year round. Even in August.",
            "mild_failure": "He pays in shillings. A coin shop gives you a fiver.",
            "failure": "He invites his Victorian friends round for brandy and cigars. They don't leave. They fight a duel in the garden.",
            "critical_failure": "He reports you to the 1887 police for 'living in sin with a toaster'. They come through the cupboard.",
            "checks": {"social": 1, "money": 1},
            "critical_success_effects": {"money": 1500},
            "effects": {"money": "+M", "happiness": "+S"},
            "sets": {"income": "+1"},
            "money_gained": {"mild_failure": 5},
        },
        {
            "label": "Make him kippers",
            "description": "Do it his way. It is still 1887 to him.",
            "critical_success": "The best kippers he's ever had. He weeps, knights you with a fish slice and goes home happy.",
            "success": "He enjoys the kippers and tells you a fascinating story about Queen Victoria's hat.",
            "mild_success": "The kippers are fine. He says so, very stiffly. The whole place smells of fish for a week.",
            "mild_failure": "You burn the kippers. He's shocked and tells you so for an hour.",
            "failure": "You set off the smoke alarm. He thinks it's the end of the world and hides under the table.",
            "critical_failure": "You set the kitchen on fire. He calls for the fire brigade by ringing a bell out of the window. A new kitchen costs far more than any lodger pays.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S", "money": "-XS"},
            "money_lost": {"critical_failure": -240},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
