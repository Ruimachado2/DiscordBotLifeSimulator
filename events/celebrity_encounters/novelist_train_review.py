# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_delphine_chapter_nine [celebrity_encounters/delphine_chapter_nine.py]: any option except pretend_to_be_asleep (in 8 to 20 days)
# --- End of story links ---

# The Novelist Reads Your Review

EVENT = {
    "id": "celeb_novelist_train_review",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Novelist Reads Your Review",
    "description": (
        "On the 5:42 to nowhere in particular, the bestselling novelist Delphine Marsh-Orlov sits "
        "down opposite you. She is reading the reviews of her latest book on her phone, and "
        "quietly muttering them aloud.\n\n"
        "'One star,' she says. 'Too many pages and the dog dies.' You wrote that review. "
        "She has not yet looked up."
    ),
    "options": [
        {
            "label": "Confess",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_one_star_roundabout"}]},
                    "success": "'The roundabout person,' she says. 'So you're like this about everything.' She takes it well and you leave with a signed copy.",
                    "failure": "She has read your roundabout review too. She performs both, in a dramatic voice, to the whole carriage.",
                }
            ],
            "description": "Honesty is the best policy. Probably.",
            "critical_success": "Delphine laughs until she cries, says it was the only honest review she has ever had and writes the dog back to life in the next edition, dedicated to you.",
            "success": "She takes it well and spends the next hour explaining why the dog had to go. You leave with a signed copy and a weird feeling of friendship.",
            "mild_success": "She raises an eyebrow, says 'noted', and returns to her phone. You get a nod at the next station.",
            "mild_failure": "She says she'll be thinking about it for years. It is a very long silence for the next four stops.",
            "failure": "She reads your review aloud, in a dramatic voice, to the whole carriage. A man in a hat gives it nine out of ten.",
            "critical_failure": "She reads out every other review you have ever written, which she has already looked up. There are quite a lot of them, and some are about toasters.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pretend to be asleep",
            "conduct": "shifty",
            "description": "Eyes closed. Slow breaths.",
            "critical_success": "You fall asleep for real and dream of a dog that is perfectly alive. You wake up two stations late, quite refreshed.",
            "success": "She leaves you alone and gets off at her stop. You decide to give the book a second chance.",
            "mild_success": "Your snoring is a bit too loud to be believable, but she lets it pass.",
            "mild_failure": "You twitch at the mention of 'dog' and she gives you a long stare.",
            "failure": "You peek at the wrong moment and meet her eyes. You close them again, but she has seen.",
            "critical_failure": "You doze off for real, talk in your sleep and say the dog should have lived. She writes it down.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Ask for a signature",
            "description": "Maybe flattery will cover it.",
            "critical_success": "She signs your arm, your bag and your ticket, and says 'a fan is a fan'. You never tell her about the review.",
            "success": "She signs your book and writes 'to a lovely stranger'. You feel only slightly like a fraud.",
            "mild_success": "She signs it 'to a reader' in a flat voice. You suspect she knows something.",
            "mild_failure": "She signs, then looks at your name and slowly raises her eyes to meet yours.",
            "failure": "She signs it 'to the one-star' in beautiful handwriting and hands it back with a tiny smile.",
            "critical_failure": "She signs the page with the dog's death on it and underlines it twice. The pen goes through the paper.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Defend your review",
            "description": "You stand by every word.",
            "critical_success": "You make a stirring argument about pacing and pet mortality. Delphine is so impressed she offers you a place on her editorial panel.",
            "success": "She argues back, you argue harder, and the carriage gets quietly invested. You part as respectful rivals.",
            "mild_success": "Neither of you gives ground but the debate is lively. Someone offers you both a sweet.",
            "mild_failure": "You lose your thread halfway and she finishes your point for you, better.",
            "failure": "Your argument collapses when you admit you only read the first half. She nods slowly.",
            "critical_failure": "Delphine bursts into tears at your arguments and the guard has to bring tissues. The whole carriage glares at you for the rest of the journey.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "stress": "+XS"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
