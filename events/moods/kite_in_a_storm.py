# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_moods_kite_in_a_storm [moods/after_moods_kite_in_a_storm.py]: run_home on a loss (in 2 to 8 days)
# --- End of story links ---

# A Kite in a Thunderstorm: a source of soggy and electrified moods
# (both at once fuse into short-circuited).

EVENT = {
    "id": "moods_kite_in_a_storm",
    "title": "A Kite in a Thunderstorm",
    "description": (
        "A storm is rolling in over the park. The sky is purple, the air smells of "
        "pennies, and you have just found a kite, a key and a very long piece of string.\n\n"
        "A man in a tricorn hat on the next bench gives you an encouraging nod."
    ),
    "options": [
        {
            "label": "Fly the kite, key and all",
            "description": "For science. Mostly for science.",
            "critical_success": "Lightning hits the kite and runs down the string into you. Your hair stands straight up, your thoughts go at the speed of light, and the man in the tricorn hat applauds and vanishes.",
            "success": "A small bolt kisses the key and fizzes down to your fingers. You walk home crackling, with your hair in a perfect sphere and three new ideas.",
            "mild_success": "A spark jumps off the key and into your nose. You feel buzzy and brilliant all evening and your hair won't lie down.",
            "mild_failure": "The rain arrives before the lightning does. The kite drowns, the key gets a static spark into your thumb and you squelch home fizzing faintly.",
            "failure": "Lightning hits the kite just as the heavens open. You are drenched and electrified at once. Smoke comes out of your ears and your phone starts receiving radio.",
            "critical_failure": "Lightning hits, the rain pours and you light up like a lamp in a puddle. An ambulance takes you home. The man in the tricorn hat writes something down.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"health": "-L"},
            "sets": {"flags": ["mood_electrified"]},
            "failure_sets": {"flags": ["mood_soggy", "mood_electrified"]},
            "deadly": "Flew a kite in a thunderstorm with a key on the string. Benjamin would have been proud",
        },
        {
            "label": "Dance in the rain",
            "description": "Nobody's watching. Probably.",
            "critical_success": "You dance like nobody is watching, and a film crew is. It's the best scene in their indie film, and you are drenched and glowing.",
            "success": "You spin, splash and sing. You get soaked to the bone and don't care at all.",
            "mild_success": "You dance for a whole song before your socks fill up. Soggy, but happy.",
            "mild_failure": "You slip on the first twirl and sit in a puddle. You stay there a while, since you couldn't get any wetter.",
            "failure": "A bus drives through the puddle next to you, perfectly on cue. Everyone on board claps.",
            "critical_failure": "You twirl into the duck pond. The ducks are furious. You walk home wet, pecked and dripping weed.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["mood_soggy"]},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Shelter under the bandstand",
            "description": "Dry, sensible and slightly crowded.",
            "critical_success": "Under the bandstand you meet a brass band also hiding from the rain. They play you a private concert and you leave humming.",
            "success": "You stay perfectly dry and watch the lightning with a nice old lady who shares her flask of tea.",
            "mild_success": "You stay mostly dry, apart from one gutter that drips on exactly the same spot of your neck for an hour.",
            "mild_failure": "The bandstand is full of teenagers who have opinions about your coat. You stay dry, but at what cost.",
            "failure": "The bandstand leaks in exactly one place, and you are standing in it. Nobody offers to swap.",
            "critical_failure": "A gust lifts the bandstand roof a full inch and drops it again. Everyone screams. You don't go to the park for a month.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "moods_hearing_the_wifi"}]},
                    "success": "Having been through all that with the wiring, you keep well away from the sparks and share the old lady's tea.",
                    "mild_success": "You shelter, twitching a bit at every flash, but dry.",
                    "failure": "The bandstand drips on the one spot you choose, and somewhere across the park a router laughs.",
                }
            ],
        },
        {
            "label": "Run home",
            "description": "It's only ten minutes. Eight if you sprint.",
            "critical_success": "You beat the rain home by one second. As the door closes, the sky opens. You feel like an action hero.",
            "success": "You make it home with only a few drops on you. A hot shower and a cup of tea later, all is well.",
            "mild_success": "You get home a bit damp around the edges, but nothing a towel can't fix.",
            "mild_failure": "You take a wrong turn and run through the worst of it. You arrive home steaming gently.",
            "failure": "You trip over the kite string and fall in the mud. Twice. Then it rains.",
            "critical_failure": "You lose your keys mid-sprint and spend the storm locked out, shouting at the letterbox.",
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-S", "fitness": "+S"},
        },
    ],
}
