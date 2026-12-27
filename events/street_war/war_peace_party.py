# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_aftermath [street_war/war_aftermath.py]: propose_a_treaty, refer_it_all_to_council_mediation on a win (next day)
# Always books:
#   home_shared_hedge [home_life/shared_hedge.py]: any option (in 8 to 18 days), if its conditions hold
#   neighbour_pip_sleepover [neighbours/pip_sleepover.py]: any option (in 6 to 16 days), if its conditions hold
# --- End of story links ---

# The Street War, an ending (after war_aftermath, a treaty or mediation that
# worked): the Intergalactic Street Party. Sets war_peace (the Galactic
# Diplomat achievement) however the options go, and tidies the saga's flags
# away. The hero and culprit options only show for those who earned them.

CLEAR = ["-war_side_street", "-war_side_aliens", "-war_diplomat", "-war_culprit", "-war_hero"]

EVENT = {
    "id": "war_peace_party",
    "title": "The Intergalactic Street Party",
    "description": (
        "The bunting is back up, this time on both sides of the street. The saucer has "
        "lowered a ramp, covered it in a Union Jack tablecloth and set out a tea urn "
        "with a very small, very polite spout. Mr Pemberton is wearing his good hat and "
        "his second-best hat, one on top of the other, for 'the occasion'.\n\n"
        "The swan is on a plinth, between the two sides, trimmed into a heart. "
        "Everybody is looking at you, and nobody is looking at the sandwiches. Which is "
        "unheard of."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Cut the ribbon on the shared hedge",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_hedge_war",
                            },
                        ],
                    },
                    "success": "Clive has trimmed the shared hedge into a handshake. You cut the ribbon and a polite cheer goes up on both sides.",
                    "failure": "You cut the ribbon, and then the saucer's ramp. Clive sighs, and starts trimming the hedge into you falling over.",
                },
            ],
            "description": "It's a hedge, with a gate, between a house and a spaceship. It's the closest thing to a border they'll ever need.",
            "critical_success": "You cut the ribbon, and the hedge, in a long ripple, bursts into bloom. It's an alien hedge, and it's lovely. Both sides cry, and you do too.",
            "success": "You cut the ribbon, and a polite cheer goes up on both sides. The hedge is, officially, shared.",
            "mild_success": "You cut the ribbon, but the scissors are an alien pair. They cut the hedge, too, and a sandwich.",
            "mild_failure": "You cut the ribbon, and a bit of the hedge. Mr Pemberton goes pale, then forgives you.",
            "failure": "You cut the ribbon, and the saucer's ramp. It falls, with a lot of tablecloth. Everyone's fine, but it's a mess.",
            "critical_failure": "You cut the ribbon, and the hedge cuts back. It's a very old, very feisty hedge, and it has a lot to say.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_peace", *CLEAR], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_peace", *CLEAR]},
        },
        {
            "label": "Teach the aliens the rules of bunting",
            "description": "Triangles only. Alternating colours. No knots at the lamp post.",
            "critical_success": "The aliens learn, quickly, and by teatime they've strung bunting across three galaxies. It's perfect, and the street weeps with pride.",
            "success": "The aliens hang the bunting in perfect triangles, to the second. Mr Pemberton gives them the thumbs-up.",
            "mild_success": "The aliens learn the rules, apart from the one about knots. The result is a little tangled.",
            "mild_failure": "The aliens hang the bunting upside down, on purpose, as a mark of respect. Mr Pemberton takes it badly.",
            "failure": "The aliens decide the bunting is 'a bit much' and put up a very tasteful banner instead. The street goes pale.",
            "critical_failure": "The aliens hang the bunting on the moon, so it can be seen from space. It can't be seen from the street.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_peace", *CLEAR], "rep": {"neighbours": "+1"}},
            "failure_sets": {"flags": ["war_peace", *CLEAR]},
        },
        {
            "label": "Accept the Order of the Bin Lid",
            "description": "It's a bin lid, on a ribbon. It's the highest honour the street can give.",
            "conditions": {"flags": ["war_hero"]},
            "critical_success": "Both sides give you the same medal, one from each. Wearing both, you look like a very smart wheelie bin. You've never been prouder.",
            "success": "Mr Pemberton places the bin lid round your neck with great ceremony. Znarf adds a sticker. You're a hero twice over.",
            "mild_success": "You get the bin lid. The ribbon is a bit short, and you have to stoop. It's lovely, though.",
            "mild_failure": "You get the bin lid, and it's the wrong bin lid. It's number 12's. They'd like it back.",
            "failure": "You trip on the way up, and the bin lid rolls down the street. The street chases it, cheering.",
            "critical_failure": "You trip on the way up, and the bin lid rolls into the saucer's engine. There is a small and very polite explosion.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XL", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_peace", *CLEAR], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_peace", *CLEAR]},
        },
        {
            "label": "Make your public apology",
            "description": "It's been coming for a while. The whole street, and some of the saucer, are listening.",
            "conditions": {"flags": ["war_culprit"]},
            "critical_success": "You apologise from a trestle table, with a microphone and no notes. By the end, you've made the street cry, and the aliens cheer. Nobody has ever been forgiven so thoroughly.",
            "success": "You say sorry, in front of everybody, and mean it. Mr Pemberton nods, slowly. The aliens give you a thumbs-up.",
            "mild_success": "You say sorry, and a few people clap. It's a start, and it's yours.",
            "mild_failure": "You say sorry, but the microphone is the saucer's. Nobody can hear a word. They see your lips move, and the tea urn clapping.",
            "failure": "You say sorry, but you start with 'to be fair', and it goes downhill. You get a cold shoulder and a warm sandwich.",
            "critical_failure": "You say sorry, and the microphone squeals. Every window on the street cracks. You're forgiven, but you'll never be forgotten.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "sets": {"flags": ["war_peace", *CLEAR], "rep": {"neighbours": "+3"}},
            "failure_sets": {"flags": ["war_peace", *CLEAR]},
        },
    ],
}
