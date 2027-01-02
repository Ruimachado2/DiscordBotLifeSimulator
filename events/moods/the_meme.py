# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_moods_the_meme [moods/after_moods_the_meme.py]: sell_the_t_shirts on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# You Are the Meme: only while a living meme (humiliated + going viral).

EVENT = {
    "id": "moods_the_meme",
    "title": "Everyone Is Sharing You",
    "description": (
        "Your worst moment is now a joke all over the internet, with words under the picture, a song and a dance. People do the dance at weddings.\n\nA man in a suit is waiting outside your door. His business card just says 'THINGS TO SELL'."
    ),
    "conditions": {"flags": ["mood_meme"]},
    "weight": 4,
    "options": [
        {
            "label": "Sell the T-shirts",
            "description": "You can't stop it, so make money.",
            "critical_success": "Your face sells a million T-shirts. You buy a small boat and name it after the joke. The joke is now a famous brand.",
            "success": "The T-shirts sell out twice. You laugh all the way to the bank, wearing one.",
            "mild_success": "The T-shirts sell, but the man in the suit takes eighty percent. Still, it's money for being embarrassed.",
            "mild_failure": "The shirts are printed upside down. A few sell, ironically.",
            "failure": "Nobody buys them. Another internet joke comes out the same day, and yours is old news by lunch.",
            "critical_failure": "The man in the suit vanishes with the money and leaves you with four thousand T-shirts of your own face.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"money": "-M", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "Your record label puts the meme on the tour merchandise. It sells out twice.",
                    "mild_success": "The fans buy a few, though they'd rather have one about the music.",
                    "failure": "The label says it does not fit the band and destroys them all.",
                }
            ],
        },
        {
            "label": "Do the dance at the wedding",
            "description": "Be proud of it. Completely.",
            "critical_success": "You turn up at a stranger's wedding, do your own dance, and the room goes wild. The bride cries. You're invited to every wedding this year.",
            "success": "You do the dance with total commitment. The crowd adores you. You are a legend, not a joke.",
            "mild_success": "You do the dance, slightly wrong. The crowd corrects you, lovingly.",
            "mild_failure": "You get the dance wrong and people say you're 'not doing it properly'. It's your dance.",
            "failure": "You trip mid-dance and fall into the cake. It becomes a second, worse meme.",
            "critical_failure": "You fall into the cake, the cake falls onto the groom, and the groom falls into the pond. A third meme is born.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Go offline for a week",
            "description": "It'll blow over. It has to.",
            "critical_success": "You spend a week in a cottage with no signal. When you come back, the internet has moved on and you've learned to bake.",
            "success": "Away from the phone, the meme fades. By the time you check, it's yesterday's news.",
            "mild_success": "It mostly blows over. A distant cousin still sends it to you once a day.",
            "mild_failure": "You last a day. Then you check, and there's a remix.",
            "failure": "Your absence starts a 'where is the meme?' trend, which is worse than the meme.",
            "critical_failure": "A hiker finds your cottage and films you. The meme returns, stronger, with a new verse.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-mood_meme"]},
        },
        {
            "label": "Explain the context",
            "description": "In a long, honest message online.",
            "critical_success": "Your message is so funny and honest that people really love you now. The joke becomes a friendly nickname.",
            "success": "People read the thread and are kind about it. A few even say sorry.",
            "mild_success": "The thread gets a few nice replies, and a few people asking where to buy the T-shirt.",
            "mild_failure": "Nobody reads past the first line. Someone takes a picture of your message and turns that into a joke too.",
            "failure": "The thread makes it worse. It's quoted in a newspaper under 'people who should log off'.",
            "critical_failure": "Your message has a spelling mistake that everyone starts repeating. It is printed on mugs by Friday.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_leaflet_rack",
                                "option": "write_your_own_leaflet",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You set it out as clearly as your surgery leaflet. People read it and are kind about it.",
                },
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} posts first, with the full story and photos. People read it and are kind.",
                    "mild_success": "{friend} defends you in the comments, with more passion than accuracy.",
                    "failure": "{friend} adds 'context' of their own, from several other occasions.",
                },
            ],
        },
    ],
}
