# The Suspicious Inheritance

EVENT = {
    "id": "family_suspicious_inheritance",
    "title": "The Suspicious Inheritance",
    "description": (
        "A man in a cape knocks on your door claiming to be your "
        "long-lost Great-Uncle Bartholomew. He has 'recently died' and "
        "has come in person to leave you his fortune.\n\n"
        "The fortune is a lighthouse, a cursed accordion and 'a debt "
        "owed to the Fish Council'. He would like a cup of tea first."
    ),
    "options": [
        {
            "label": "Accept everything",
            "description": "Free lighthouse. What could go wrong?",
            "success": "The lighthouse is gorgeous and the Fish Council turn out to be a lovely book club. They waive the debt in exchange for you hosting Thursdays.",
            "failure": "The accordion plays itself at 3am every night. The Fish Council send a herring to collect the debt. The herring is very persistent.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"}
        },
        {
            "label": "Ask for a death certificate",
            "description": "He looks quite alive for a dead man.",
            "success": "He produces one, written in crayon. You gently uncover that he's actually your neighbour Clive, bored in retirement. You become firm friends.",
            "failure": "The certificate is perfectly legitimate and signed by six notaries. You have insulted a ghost. The ghost now lives in your airing cupboard and sulks.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+M"}
        },
        {
            "label": "Play the cursed accordion",
            "description": "Lean into the curse.",
            "success": "The curse turns out to be 'unstoppable talent'. You play one sea shanty and an entire passing ferry bursts into applause.",
            "failure": "The curse turns out to be 'every seagull within 10 miles answers the call'. They all come. They stay for the weekend.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "-S"}
        },
        {
            "label": "Just make him a cup of tea",
            "description": "Manners first, inheritances later.",
            "success": "It's the best tea he's had in 80 years (alive or otherwise). He weeps, adds a sum of money to the will and leaves contentedly through the wall.",
            "failure": "You use the wrong mug. He is so offended that he writes you out of the will and leaves everything to your cat. Your cat is insufferable about it.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "-M"}
        }
    ]
}
