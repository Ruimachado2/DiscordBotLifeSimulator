# The Book Club That Never Reads

EVENT = {
    "id": "friend_book_club",
    "stages": ["adult", "senior"],
    "title": "The Book Club That Never Reads",
    "description": (
        "Your friends' book club has met monthly for nine years. Nobody "
        "has ever read a book. There is wine, gossip, and lately a large, "
        "smooth stone on the coffee table that everyone talks to.\n\n"
        "Tonight, it's your turn to choose the book. Everyone is looking "
        "at you. So, you suspect, is the stone."
    ),
    "options": [
        {
            "label": "Pick an actual book",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_lent_book",
                                "option": "read_it_start_to_end_notes_and_all",
                            }
                        ]
                    },
                    "success": "You bring the novel with your friend's notes in the margins. Nobody reads the book, but everybody reads the notes aloud. A record night and the good biscuits.",
                    "failure": "You bring the novel with the notes in the margins. The group finds the one about you on page 112.",
                    "critical_success": "The margin notes are such a hit that the club votes to only ever read other people's scribbles. You are made president.",
                }
            ],
            "description": "A real one, with words in it.",
            "critical_success": "Everyone reads it. Everyone loves it. The discussion goes on till 2am and the stone is quietly put in the garden.",
            "success": "Two people read it, which is a club record. You get a round of applause and the good biscuits.",
            "mild_success": "One person read the back cover. It's a start, and there's still wine.",
            "mild_failure": "Nobody reads it. They spend the night discussing the cover, and whether it looks like Brian.",
            "failure": "The group is furious at being given homework. You're asked to choose a nicer wine next time instead.",
            "critical_failure": "You're voted out of the book club for 'trying to make it about books'. The stone gets your chair.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
        },
        {
            "label": "Choose the stone's favourite",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_frog_ring"]},
                    "success": "Your frog ring goes warm and the stone seems to hum back. Everyone agrees the two of them have met. You are hailed as the chosen one.",
                    "failure": "The stone takes a dislike to your frog ring. Members leave tiny offerings on your doorstep, mostly flies.",
                }
            ],
            "description": "Ask it. Quietly.",
            "critical_success": "The stone 'picks' a book of poems, everyone feels strangely moved, and you find a tenner under the stone afterwards.",
            "success": "Everyone agrees the stone has excellent taste. You're hailed as the stone's chosen one.",
            "mild_success": "The stone stays silent, so you choose a cookbook. The club cooks it instead of reading it. Lovely evening.",
            "mild_failure": "Two members disagree on what the stone wants. The club splits into two small groups, over cheese.",
            "failure": "You're now 'the one the stone talks to'. Members leave tiny offerings on your doorstep. It's unsettling.",
            "critical_failure": "The group begins worshipping the stone properly, with robes, and they want your front room for meetings.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Bring very strong homemade wine",
            "description": "Your uncle's recipe. The label just says 'NO'.",
            "critical_success": "The best book club ever. Someone recites a whole novel from memory. Nobody knows which one, but it's beautiful.",
            "success": "The wine is a triumph. Everyone dances and swears to read a book next month.",
            "mild_success": "The wine is fine, but everyone's teeth go a bit purple for a week.",
            "mild_failure": "Someone tries to fight the stone. The stone wins. You wake up feeling like the stone.",
            "failure": "The wine is so strong it could remove paint. Everyone sees colours that don't exist yet, and the morning is awful.",
            "critical_failure": "One sip of uncle's wine and your heart decides it has done enough for one lifetime.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "failure_sets": {"flags": ["mood_hungover"]},
            "deadly": "Drank uncle's homemade wine at book club. The label did say NO",
        },
        {
            "label": "Skip it this month",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "friend_book_club", "option": "choose_the_stone_s_favourite"}
                        ]
                    },
                    "success": "A peaceful evening at home. A card arrives: 'The stone understands.' It is restful, mostly.",
                    "failure": "They gossip about you all night. The stone, they say, has not been the same since you left it.",
                }
            ],
            "description": "Say you've got a cold.",
            "critical_success": "You have a quiet night in and actually read a book. It's wonderful. You feel smug for days.",
            "success": "A peaceful evening at home. The club barely notices, which is restful.",
            "mild_success": "You miss a juicy bit of gossip, but get an early night.",
            "mild_failure": "They choose the book for you in your absence. It's 900 pages about turnips.",
            "failure": "They gossip about you all night. By morning, the rumour is that you've joined a cult.",
            "critical_failure": "They bring the stone round to your house to 'help with your cold'. It stays.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "critical_success_sets": {"flags": ["mood_smug"]},
        },
    ],
}
