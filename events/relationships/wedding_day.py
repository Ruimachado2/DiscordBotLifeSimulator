# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_proposal [relationships/the_proposal.py]: any option except not_yet on a win (in 5 days)
# --- End of story links ---

# The Wedding Day

EVENT = {
    "id": "rel_wedding_day",
    "followup_only": True,
    "conditions": {"partner": "married"},
    "title": "The Wedding Day",
    "description": (
        "It's the big day! The venue is booked, the guests are arriving, "
        "and {partner} looks wonderful.\n\n"
        "Then the best man reports that a goat has got into the marquee. "
        "Nobody knows whose goat it is. It is eating the cake."
    ),
    "options": [
        {
            "label": "Make the goat a guest",
            "description": "It's here now. Give it a bow tie.",
            "critical_success": "The goat carries the rings, eats only the weeds and poses for every photo. The photographer wins an award. The goat takes the credit, and the taxi home.",
            "success": "The goat walks down the aisle with the rings. Everybody agrees it's the best wedding they've ever been to. The goat goes home with you, in the taxi.",
            "mild_success": "The goat carries the rings down the aisle, then eats the bouquet. Nobody gets to catch it, because the goat already has. It follows you home afterwards.",
            "mild_failure": "The goat eats the order of service and headbutts the best man. You get married anyway, with some improvised hymns.",
            "failure": "The goat eats the rings, the vows and the vicar's notes. You get married anyway, from memory.",
            "critical_failure": "The goat eats the rings, the vows, the vicar's robe and most of the marquee. You get married in a field, in the rain, with the goat as witness.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_surprise_cupboard",
                                "option": "negotiate_with_the_goat",
                            }
                        ]
                    },
                    "critical_success": "It's the goat from the surprise party, and it's brought you a present. It carries the rings down the aisle like a professional.",
                    "success": "You recognise that goat. A party hat and a quiet word, and it walks down the aisle with the rings. Everybody agrees it's the best wedding they've ever been to.",
                    "mild_failure": "The goat from the cupboard remembers you, and starts on your sleeve during the vows.",
                    "failure": "The goat remembers your sleeve from the cupboard. It eats that, then the vows. You get married anyway.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-M", "failure": "-S"},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Buy a new cake in an hour",
            "description": "A race against time and the bakery's closing hours.",
            "critical_success": "The baker opens up specially and hands you a five-tier masterpiece with a tiny sugar goat on top. It's the talk of the wedding.",
            "success": "You sprint into the bakery as it closes and leave with a five-tier masterpiece. The guests never knew.",
            "mild_success": "You get a cake back in time, but it's a birthday cake. It says 'Happy 60th Brenda'. Everyone sings anyway.",
            "mild_failure": "You get back with the cake just as the speeches end. It's squashed from the run. It's mostly a pile now.",
            "failure": "The only cake left is shaped like a dinosaur. It is in all the photos.",
            "critical_failure": "You trip on the way back and land face first in the cake. You're covered in icing in every photo. The goat licks you clean.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M", "stress": "+S"},
        },
        {
            "label": "Elope right now",
            "description": "Grab {partner}. Leave out the back.",
            "critical_success": "You marry on a beach, the ice cream man gives you each a free ice cream, and the guests send a postcard: 'we kept the goat'.",
            "success": "You run off and get married on a beach by a man selling ice cream. It's perfect. The guests eat what the goat didn't.",
            "mild_success": "You marry on the beach, but it's freezing. The ice cream man's hands are shaking too much to hold the vows. It's still lovely.",
            "mild_failure": "You get as far as the motorway service station before the vicar rings. You turn back. Nobody says anything, which is worse.",
            "failure": "The vicar catches you at the car park. You are walked back inside, held by the elbow.",
            "critical_failure": "You slip on goat leftovers sprinting to the car. The vicar finds you flat on your back and delivers a lecture right there.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": 15, "social": "-S"},
        },
        {
            "label": "Let Grandma handle it",
            "description": "She's dealt with worse.",
            "conditions": {"age": {"max": 49}},
            "critical_success": "Grandma sorts the goat, the cake, the DJ and a forty-year family feud in ten minutes. Her speech will be talked about forever.",
            "success": "Grandma has the goat out, the cake repaired and the DJ sorted in ten minutes. She's the real star of the day.",
            "mild_success": "Grandma gets the goat out and the cake fixed, but also takes the microphone for twenty minutes. Her speech is mostly about her own wedding.",
            "mild_failure": "Grandma handles it, loudly, in front of everyone. The guests now know the goat belongs to your uncle.",
            "failure": "Grandma handles it by adopting the goat. It's coming on the honeymoon.",
            "critical_failure": "Grandma handles it by challenging the goat to a fight. The goat wins. Grandma demands a rematch at the reception.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_extreme_grandparent"}]},
                    "success": "Grandma, known online as xX_DeathNana_Xx, clears the goat, the cake and the DJ all in one go. Her fans send a toaster.",
                    "mild_success": "Grandma sorts most of it between rounds on her handheld.",
                    "failure": "Grandma live-streams the goat. Forty thousand strangers vote for it to come on the honeymoon, and she lets it.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+M"},
        },
        {
            "label": "Hand your best friend the microphone",
            "description": "They've written a speech. It has chapters.",
            "critical_failure": "They name three of your exes and one of theirs.",
            "failure": "Chapter four is about your feet.",
            "mild_failure": "It goes on until the food is cold.",
            "mild_success": "A decent speech with one awkward bit.",
            "success": "Everyone in the marquee cries, even the goat.",
            "critical_success": "The finest best man speech ever given. People ask your friend to speak at their weddings too.",
            "conditions": {
                "flags": ["best_friend"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+M",
            },
        },
    ],
}
