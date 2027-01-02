# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_grandad_remembers [time_travel/grandad_remembers.py]: make_sure_he_meets_gran on a win (in 2 to 7 days)
# --- End of story links ---

# Your Grandad Is in Your Class

EVENT = {
    "id": "time_teenage_grandad",
    "stages": ["teen"],
    "weight": 0.6,
    "title": "Your Grandad Is in Your Class",
    "description": "There's a new boy in your form. He's wearing flared trousers, calls everyone \"daddy-o\" like people did long ago and has your grandad's exact nose. He IS your grandad, aged sixteen, from 1971.\n\nHe hasn't met your gran yet. She's in his history class. In 1971. This is all very complicated.",
    "options": [
        {
            "label": "Help him fit in",
            "conduct": "kind",
            "description": "Teach him modern slang.",
            "critical_success": "Your grandad becomes the coolest kid in school. He goes back to 1971 and invents three dances. You remember him teaching you them.",
            "success": "He fits in well and has a great time. You have a new friend who happens to be your grandad.",
            "mild_success": 'He fits in mostly, but keeps using old words like "far out" at the wrong moments.',
            "mild_failure": "He tries modern slang on the headteacher. It doesn't go well.",
            "failure": "He starts a band. It's terrible. Everyone knows you're related.",
            "critical_failure": "He becomes more popular than you. In your own school. Then he steals your crush.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
        },
        {
            "label": "Make sure he meets Gran",
            "description": "Otherwise you might not exist.",
            "critical_success": "You set them up perfectly. Your grandad goes home and marries your gran a bit sooner than before, and you feel stronger than ever.",
            "success": 'He goes home talking about "that girl in history". Phew. You feel more solid already.',
            "mild_success": "He goes home and talks to her eventually. You flicker a bit, but you're fine.",
            "mild_failure": "He goes home talking about a different girl. Your hand is slightly see-through.",
            "failure": "He refuses to go home. You start fading at the edges. It's very itchy.",
            "critical_failure": "He goes home and marries Margaret from the chip shop. You're now a completely different person with a different nose.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Ask him about the old days",
            "description": "Get the real stories.",
            "critical_success": "He tells you everything, including where he buried a tin of gold coins in 1972. You dig it up. It's still there.",
            "success": "He tells you amazing stories. You'll never look at your grandad the same way again.",
            "mild_success": "He tells you a few things. Most of them are about a motorbike.",
            "mild_failure": "He tells you something about your gran you really didn't need to know.",
            "failure": "He asks you about the future instead and you accidentally tell him the football results. History changes slightly.",
            "critical_failure": "He asks you who wins the 1974 World Cup, places a big bet, and in 2026 you're now rich and also never existed.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_gained": {"critical_failure": "+L", "critical_success": "+XL"},
        },
        {
            "label": "Pretend you've never met",
            "conduct": "selfish",
            "description": "This is too weird.",
            "critical_success": "You avoid him all term and he goes back to 1971 happy. At Christmas, real Grandad winks at you over the turkey.",
            "success": "You keep out of each other's way. He goes home. Nothing changes. Good.",
            "mild_success": 'You avoid him, but he keeps saying you look "really familiar".',
            "mild_failure": "He follows you around asking why you keep hiding.",
            "failure": "He thinks you're being rude and tells your teacher. In 1971, that's a big deal.",
            "critical_failure": "He finds out you're avoiding him and goes home in a sulk. At Christmas, real Grandad is a bit cold with you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
