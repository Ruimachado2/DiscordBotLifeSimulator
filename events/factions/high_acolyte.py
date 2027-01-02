# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_cult_ritual [factions/cult_ritual.py]: volunteer on a big win (in 5 to 14 days)
# --- End of story links ---

# The High Acolyte has duties.

EVENT = {
    "id": "faction_high_acolyte",
    "title": "Duties of a High Acolyte",
    "faction": "cult",
    "description": "Being made High Acolyte on the Night of Modest Wonders turns out to come with a list of weekly jobs. This week it is your turn to choose the Modest Wonder.\n\nThirty beige robes wait on your lawn. Bartholomew the sacred llama waits too, and he has seen a lot of wonders.",
    "after": {
        "event": "faction_cult_ritual",
        "option": "volunteer",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Make a kettle boil",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["signed_rockstar"],
                    },
                    "success": "Your fans have followed you in: there are three hundred beige robes on the lawn now. They go silent for the kettle, which is perfectly modest.",
                    "failure": "Three hundred of your fans are on the lawn when the fuse blows, and they cheer for an encore.",
                },
            ],
            "description": "Nothing flashy. The llama values humility.",
            "critical_success": "It boils exactly as the last chant ends. Grown cultists weep. Bartholomew nods, which he has never done.",
            "success": "The kettle boils. It is perfectly modest, and everyone gets a cup.",
            "mild_success": "It boils, eventually. Very modest indeed.",
            "mild_failure": "You forgot to fill it.",
            "failure": "The fuse blows for the whole street.",
            "critical_failure": "The kettle speaks. That is far too much wonder, and the llama turns his back.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Attempt something grand",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["signed_rockstar"],
                    },
                    "success": "Your three hundred fans in beige hold up their lighters and it works, gloriously. Bartholomew is appalled by the numbers.",
                },
            ],
            "description": "You're High Acolyte. Aim high.",
            "critical_success": "You make it snow indoors, gently. Even Bartholomew is too enchanted to be offended.",
            "success": "It is grand, and it works, and you get away with it.",
            "mild_success": "It half works. The half is modest, so nobody minds.",
            "mild_failure": "Too grand. The llama spits.",
            "failure": "The wonder sets fire to a hedge.",
            "critical_failure": "You summon nothing at all, extremely loudly, in front of everyone.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"social": "-S", "stress": 15},
            "failure_sets": {"rep": {"cult": "-1"}},
        },
        {
            "label": "Hand back the hood",
            "description": "Kindly, and with biscuits.",
            "critical_success": "They are so moved by your humility that they give you a smaller, nicer hood you can wear as a friend.",
            "success": "They understand. Stepping down is the most modest wonder of all.",
            "mild_success": "They understand, mostly, and keep the biscuits.",
            "mild_failure": "They keep handing the hood back through your letterbox.",
            "failure": "There is a leaving ceremony. It lasts all night.",
            "critical_failure": "Bartholomew eats the hood with you half in it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "sets": {"rep": {"cult": "-1"}},
        },
    ],
}
