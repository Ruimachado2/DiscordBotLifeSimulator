# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   adolescence_hoodie_owner [adolescence/adolescence_hoodie_owner.py]: keep_wearing_it_and_say_nothing (in 40 to 100 days)
# --- End of story links ---

# The Borrowed Hoodie

EVENT = {
    "id": "adolescence_borrowed_hoodie",
    "stages": ["teen"],
    "title": "The Borrowed Hoodie",
    "description": (
        "Three weeks ago someone lent you their hoodie on a cold bus stop. It is "
        "very soft. It smells faintly of fabric conditioner and mild regret.\n\n"
        "You have worn it every day since. They have now started looking at it "
        "across the corridor, the way you look at a library book you know is overdue."
    ),
    "options": [
        {
            "label": "Return it washed and folded",
            "conduct": "honest",
            "description": "Do the decent thing, with a little bag.",
            "critical_success": "You hand it over in a ribbon-tied bag. They are so touched they lend you another one, and a friendship is born.",
            "success": "They thank you warmly and say you could have kept it. You feel decent and slightly cold.",
            "mild_success": "They take it with a nod. It shrank a bit in the wash, but they're too polite to say.",
            "mild_failure": "It comes out of the wash a different colour. You hand it over anyway, and say nothing.",
            "failure": "You fold it so tightly it creases for ever, and they hold it up like evidence.",
            "critical_failure": "You hand over the wrong bag. It contains your PE socks, and everyone saw.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You hand it over in a ribbon-tied bag. They are so touched they lend you another one. {friend} eyes it and asks if this is a new best friend. It isn't, but it's close.",
                }
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Keep wearing it and say nothing",
            "conduct": "shifty",
            "description": "If you act confident, it becomes yours.",
            "critical_success": "They never mention it again, and a week later a rumour starts that you invented the hoodie.",
            "success": "Nobody says a word. You are warm and morally fuzzy.",
            "mild_success": "They stare at it twice but give up. You keep it, with a very small stomach ache.",
            "mild_failure": "They start wearing a very similar hoodie to make a point.",
            "failure": "They loudly say 'nice hoodie' in front of the whole bus.",
            "critical_failure": "It has their name on a tag inside the collar, and the PE teacher reads it aloud.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Swap it for one of yours",
            "description": "A fair trade, if you squint.",
            "critical_success": "Your hoodie turns out to be exactly the one they lost in Year 8. You are a hero.",
            "success": "They accept it, with a bit of a shrug. Everybody is warm.",
            "mild_success": "They like yours a bit less, but it'll do.",
            "mild_failure": "Yours has a hole in the elbow that you forgot to mention.",
            "failure": "They say yours smells like a bonfire. It does.",
            "critical_failure": "Yours has a sweet wrapper, a note from your gran and a tooth in the pocket.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Pretend you've never seen it",
            "conduct": "shifty",
            "description": "What hoodie? You're wearing a jumper.",
            "critical_success": "They question their own memory so deeply that they apologise to you.",
            "success": "They shrug. Maybe it was someone else's.",
            "mild_success": "They look doubtful but let it go, for now.",
            "mild_failure": "You're caught wearing it on the school photo retakes.",
            "failure": "They gently point out it's the same hoodie, and that you are wearing it.",
            "critical_failure": "You deny it so hard that you end up buying them a new one, just to end the scene.",
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
