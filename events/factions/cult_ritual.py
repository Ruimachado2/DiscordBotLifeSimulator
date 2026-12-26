# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   faction_high_acolyte [factions/high_acolyte.py]: volunteer on a big win (in 5 to 14 days)
# --- End of story links ---

# Once the cult likes the character, it asks for help with a ritual.

EVENT = {
    "id": "faction_cult_ritual",
    "title": "The Llama Needs a Volunteer",
    "description": (
        "Your friends from the Cult of the Lesser Llama turn up at your door in "
        "their best beige robes. Tonight is the Night of Modest Wonders, and the "
        "ritual needs a volunteer.\n\n"
        "They promise it's perfectly safe. They've practised on a cardboard cutout."
    ),
    "faction": "cult",
    "conditions": {"rep": {"cult": {"min": 2}}},
    "weight": 2,
    "options": [
        {
            "label": "Volunteer",
            "description": "For the llama.",
            "critical_success": "The ritual works. A small, warm light fills you, and for a week everything goes very slightly right. The cult makes you a High Acolyte.",
            "success": "The chanting is lovely and you feel very calm. Everyone hugs you afterwards. You are one of them now, in a good way.",
            "mild_success": "Nothing much happens, but they say you did very well. You get a robe with your name on it.",
            "mild_failure": "The incense sets off your smoke alarm. The ritual ends with the fire brigade and an awkward chat.",
            "failure": "You sneeze during the sacred moment and blow out every candle. The llama's displeasure is noted.",
            "critical_failure": "You fall into the ceremonial paddling pool. The cult says it's an omen. It isn't a good one.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"cult": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "ambush_cult", "option": "do_the_penance"}]
                    },
                    "success": "After your night of penance and hay, the chanting feels easy. Everyone hugs you afterwards, Bartholomew very nearly included.",
                    "failure": "You sneeze during the sacred moment and blow out every candle. 'Penance,' somebody whispers, and you both know where the hay is kept.",
                },
            ],
        },
        {
            "label": "Help with the snacks instead",
            "description": "Every cult needs a caterer.",
            "critical_success": "Your llama biscuits are the hit of the night. The cult adopts them as a holy snack.",
            "success": "The snacks are great, the ritual goes well, and nobody asked you to chant. Perfect.",
            "mild_success": "The snacks are fine. Someone says the llama would approve. That's nice.",
            "mild_failure": "You bring cheese and onion crisps. The Lesser Llama is lactose intolerant, apparently.",
            "failure": "You burn the sausage rolls. The ritual happens in a cloud of smoke and disappointment.",
            "critical_failure": "You serve llama-shaped jelly. They are horrified. You meant it lovingly.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Politely say you're busy",
            "description": "There's a film on.",
            "critical_success": "They understand completely and leave you a flapjack. You watch your film in peace.",
            "success": "They're disappointed but kind. The llama, they say, is patient.",
            "mild_success": "They leave, but you hear chanting outside your window until midnight.",
            "mild_failure": "They keep knocking every ten minutes to ask if you've finished being busy.",
            "failure": "They take it very personally and leave a sad little llama on your doorstep.",
            "critical_failure": "They do the ritual in your front garden anyway. Your neighbours have questions.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"cult": "-1"}},
            "failure_sets": {"rep": {"cult": "-1", "neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "faction_cult_leaflet"}]},
                    "success": "They're disappointed but kind, and leave a leaflet, which you have seen before. The llama, they say, is patient.",
                },
            ],
        },
    ],
}
