# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_hat_weather [hairdressers/hat_weather.py]: cut_it_yourself (in 2 days)
# --- End of story links ---

# The Fringe Emergency

EVENT = {
    "id": "hair_fringe_emergency",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Fringe Emergency",
    "description": "Your fringe has grown past your eyebrows and you have just walked into a door. There are kitchen scissors within reach.",
    "options": [
        {
            "label": "Cut it yourself",
            "description": "How hard can a straight line be?",
            "critical_success": "A perfect fringe, first go. People ask who did it and you decline to say, mysteriously.",
            "success": "It's straight enough. You can see again and nobody stares.",
            "mild_success": "It slopes a little. From one side it looks deliberate.",
            "mild_failure": "You chase the line upwards, evening it out. It is now very short and still not even.",
            "failure": "You have a fringe the length of a toothbrush bristle. Children are curious.",
            "critical_failure": "You sneeze mid-snip. What remains can only be described as a gap.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"flags": ["hair_home_cut"]},
            "failure_sets": {"flags": ["hair_home_cut", "mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "hair_hat_weather"}]},
                    "success": "You have learned from last time. One small snip, then you put the scissors in another room.",
                    "failure": "You swore never again after the hat weather. You were right to.",
                },
            ],
        },
        {
            "label": "Get it done properly",
            "description": "A professional. Ten minutes.",
            "critical_success": "The barber is so pleased to be asked nicely that they trim your neck and ears and cheer you up, all for free.",
            "success": "Snip, snip, done. You can see the horizon again.",
            "mild_success": "It's a decent trim, though a bit shorter than you asked.",
            "mild_failure": "They only had time to do the left side before lunch.",
            "failure": "The barber was having a bad day and it shows, mostly on you.",
            "critical_failure": "You said 'just a bit off the top'. They heard 'off'.",
            "effects": {"money": "-XS", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "hair_mirror_reveal", "option": "say_lovely"}]
                    },
                    "success": "The barber remembers that you love everything they do, and for once they're right.",
                    "failure": "The barber remembers that you called the last one lovely, and has gone further in the same direction.",
                },
            ],
        },
        {
            "label": "Buy a headband",
            "description": "Push the problem back.",
            "critical_success": "The headband is a triumph. Three people copy you by Friday.",
            "success": "Hair out of your eyes, and you still look smart. Done.",
            "mild_success": "It works, though it gives you a slight headache behind the ears.",
            "mild_failure": "It flies off every time you frown, and you're frowning a lot.",
            "failure": "It flies off into a stranger's soup.",
            "critical_failure": "It flies off so hard that it takes a lampshade with it, and the lampshade wasn't yours.",
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "difficulty": "easy",
        },
        {
            "label": "Embrace it",
            "description": "You are a fringe person now.",
            "critical_success": "You become known as the mysterious one. Strangers tell you their secrets.",
            "success": "It suits you, in a dreamy way. You stop walking into doors because you remember where they are.",
            "mild_success": "Some people like it. None of them can tell whether you're awake.",
            "mild_failure": "You greet a coat stand warmly and wait for an answer.",
            "failure": "You walk into the same door again, and it seems pleased.",
            "critical_failure": "You follow the wrong pair of shoes home and have a long, awkward tea with their owner.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
