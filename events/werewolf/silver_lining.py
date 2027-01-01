# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wolf_cure_pack_card [werewolf/where_are_they_now.py]: any option except embrace_the_wolf on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# A Silver Lining

EVENT = {
    "id": "wolf_cure",
    "forms": ["werewolf"],
    "title": "A Silver Lining",
    "description": (
        "A leaflet comes through your door: 'LYCANTHROPY? Ask Madame "
        "Zelda about our 100% guaranteed* cure.'\n\n"
        "The asterisk leads to very small print that just says 'mostly'."
    ),
    "options": [
        {
            "label": "Book Madame Zelda's cure",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_specific_fortune",
                                "option": "become_a_fortune_teller_too",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'My rival from the pier,' says Zelda, and charges you the professional rate, which is double. You never sprout fur again.",
                    "failure": "Zelda gives her old rival a lovely glossy coat. You are still a werewolf, and she looks very pleased about it.",
                },
                {
                    "conditions": {"happened": [{"event": "super_specific_fortune"}]},
                    "success": "It's Zelda from the pier. 'I did see this coming,' she says, waves some sage and charges you a fortune. You never sprout fur again.",
                    "failure": "It's Zelda from the pier, and she did see this coming. You get a lovely glossy coat and you are still a werewolf.",
                },
            ],
            "description": "Silver, sage and a dance at midnight.",
            "critical_success": "The cure works perfectly. You never sprout fur again, and Zelda throws in a palm reading that promises a long, hairless life.",
            "success": "Zelda waves some sage, sings something in Latin and charges you a fortune. You never sprout fur again.",
            "mild_success": "The cure works and you're human again, but the midnight dance leaves you with a sneezing fit every time anyone says 'moon'.",
            "mild_failure": "The cure half works: your fur falls out, then grows back by the next full moon. Still a werewolf. Still out of pocket.",
            "failure": "Zelda's cure gives you a lovely glossy coat. You are still a werewolf, but a very shiny one.",
            "money_lost": {"critical_failure": -200},
            "critical_failure": "Zelda's cure makes you a werewolf in the daytime too. It wears off, eventually, by which point Zelda and your money have moved to Spain.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "sets": {"form": "human"},
        },
        {
            "label": "Find a scientific cure",
            "description": "Lab coats. Test tubes. Hope.",
            "critical_success": "Your serum cures you and any werewolf who asks nicely. You win a major science prize and a grateful fruit basket from the full moon community.",
            "success": "You develop a serum that cures you, and publish it. You win a minor science prize and lose a lot of hair.",
            "mild_success": "The serum works and you're human again, but you're bald as an egg for six months and the paper comes out under your lab partner's name.",
            "mild_failure": "The serum makes you itch for a week and changes nothing else. Still a werewolf. Your lab partner now refuses to share a bench.",
            "failure": "The serum turns you purple for a week. Still a werewolf. Now a purple one.",
            "critical_failure_effects": {"health": -30, "social": -25},
            "critical_failure": "The serum explodes. The lab is carpeted in fur, nobody can prove whose, and the university bans you from science for life.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "human"},
            "money_gained": {"success": "+S", "critical_success": "+M"},
        },
        {
            "label": "Embrace the wolf",
            "description": "Fur is warm. Teeth are useful.",
            "critical_success": "You become a proud werewolf influencer. Your moonlit yoga videos go viral and the online pack elects you leader.",
            "success": "You join an online community of werewolves. They meet monthly, obviously. You've never felt so accepted.",
            "mild_success": "You join an online werewolf group. The meetings are great, but the group chat never stops howling.",
            "mild_failure": "You try to embrace it, but every full moon still ruins your best trousers. Acceptance is a slow process.",
            "failure": "You bin the leaflet. Then, at the next full moon, you eat the bin.",
            "critical_failure": "You embrace the wolf a little too much and chase the postie down the street. The post office stops delivering to you. You're on a list.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"happiness": "+M", "social": "+S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Ask your vet",
            "description": "They've seen worse.",
            "critical_success": "The vet cures you with one jab, adds a lollipop and a sticker that says 'Brave'. You're human again and your teeth have never looked better.",
            "success": "The vet gives you a jab and a lollipop. The wolf never comes back. The bill is very reasonable.",
            "mild_success": "The jab works and you're human again, but you have to wear a cone round your neck for a week, just in case.",
            "mild_failure": "The vet takes your temperature the way vets do with dogs. It cures nothing. You leave a werewolf, with your dignity in tatters.",
            "failure": "The vet microchips you and sends a reminder for your booster every year.",
            "critical_failure": "The vet gives you a flea treatment, a worming tablet and a new name, 'Rex'. You're still a werewolf, and now you have a kennel booking.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "sets": {"form": "human"},
        },
    ],
}
