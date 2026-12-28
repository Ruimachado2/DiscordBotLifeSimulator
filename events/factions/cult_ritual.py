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
            "success": "The chanting is lovely and you feel very calm. Everyone hugs you afterwards and somebody hands you a hood. You're a High Acolyte now, which they mention very modestly.",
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
                    "success": "After your night of penance and hay, the chanting feels easy. They make you a High Acolyte and everyone hugs you, Bartholomew very nearly included.",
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
            "description": "There's a film on. And perhaps every night from now on.",
            "choice_sets": {"flags": ["-llama_follower"]},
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
        {
            "label": "Play them a humble song",
            "description": "Three chords, no lights, no hair.",
            "critical_failure": "Out of habit you end with a stage dive onto Bartholomew.",
            "failure": "You do a guitar solo. It lasts eleven minutes. It is not humble.",
            "mild_failure": "Somebody at the back asks for your autograph, and the elders glare at you, not them.",
            "mild_success": "A quiet little song. They allow that it was fairly modest.",
            "success": "You play it so softly that the llama dozes off. There is no higher praise.",
            "critical_success": "Bartholomew hums along. The cult has never seen it, and they weep into their beige sleeves.",
            "conditions": {
                "flags": ["signed_rockstar"],
            },
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "cult": "+2",
                },
            },
            "failure_sets": {
                "rep": {
                    "cult": "-1",
                },
            },
        },
        {
            "label": "Sneak your face onto the leaflets",
            "description": "Good for membership. Great for record sales.",
            "critical_failure": "The leaflet comes out with your face bigger than the llama's. The cult is appalled.",
            "failure": "An elder catches you at the photocopier.",
            "mild_failure": "The photo is of your bad side, and they notice anyway.",
            "mild_success": "A small picture slips through. You pick up a few fans in beige.",
            "success": "The leaflets fly off the doorsteps, and your gigs fill with hooded figures who buy shirts.",
            "critical_success": "Nobody in the cult notices a thing, and half the town joins both the fan club and the flock.",
            "conditions": {
                "flags": ["signed_rockstar"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+L",
                "money": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "failure_sets": {
                "rep": {
                    "cult": "-2",
                },
            },
        },
        {
            "label": "Give up the band for the llama",
            "description": "No more stage. No more royalties. One small llama.",
            "critical_failure": "Your farewell speech has a smoke machine. They refuse the offering, and you keep the band by default.",
            "failure": "You announce it so grandly that they rule it too showy to count.",
            "mild_failure": "You can't quite hand over the plectrum. They say to come back when you mean it.",
            "mild_success": "You hang up the guitar with only a small sigh. The cult welcomes you properly.",
            "success": "You quit without any fuss at all. It is the most modest thing they have ever seen.",
            "critical_success": "You quit so quietly that nobody notices for a week. Bartholomew lays his head in your lap.",
            "conditions": {
                "flags": ["signed_rockstar"],
            },
            "difficulty": "hard",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-XL",
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-signed_rockstar"],
                "income": "-8",
                "rep": {
                    "cult": "+3",
                },
            },
        },
    ],
}
