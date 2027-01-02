# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_pocket_fog_machine [inventions/pocket_fog_machine.py]: spook_the_neighbours (in 3 to 8 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "invent_fogging_back",
    "after": {
        "event": "invent_pocket_fog_machine",
        "option": "spook_the_neighbours",
        "outcome": "any",
        "in_days": [3, 8],
    },
    "title": "Something's Fogging Back",
    "description": "You did it to the neighbours with a machine the size of an orange. Tonight you look out, and next door's garden has gone. So has the fence. A wall of **fog** is coming slowly over your lawn, and it doesn't smell of lavender. It smells of gravy.\n\nSomewhere inside it, somebody's trying not to laugh.",
    "options": [
        {
            "label": "Fog them back",
            "description": "You've still got the button.",
            "critical_success": "The two fogs meet over the fence and roll about like puppies. The whole street comes out to walk about in it, and nobody can tell whose house is whose, and there's gravy.",
            "success": "You give them four minutes of the good stuff. There's coughing, and then clapping. You call it a draw.",
            "mild_success": "Lavender, toast and gravy. It's not unpleasant. Somebody gets lost and stays for supper.",
            "mild_failure": "The button sticks. You have to sit on it until Tuesday.",
            "failure": "You fog yourself. You hear them come over and close your gate for you, very kindly.",
            "critical_failure": "It rains toast. The number 9 bus has to be guided in with a bell, and the driver knows your name.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Walk into it with your hands up",
            "description": "You had it coming.",
            "conduct": "honest",
            "critical_success": "You're led gently through the gravy to a table laid for eight. They'd only wanted an excuse to have you over. There are Yorkshire puddings.",
            "success": "'Now we're even,' says a voice, and a hand gives you a towel. You are, too.",
            "mild_success": "You walk into the pond. They come and get you, though, and they're nice about it.",
            "mild_failure": "You say sorry to a hedge, and then to another hedge.",
            "failure": "You walk in, and right through, and out the other side. You're two streets away, and it's cold.",
            "critical_failure": "You apologise from the heart, for ages, in detail. The fog lifts. There are about thirty of them. They've got chairs.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Ring the fire brigade",
            "description": "And say you've no idea how it started.",
            "conduct": "shifty",
            "critical_success": "Four engines come. The firefighters go in one end and come out the other with a plate each. Nobody ever finds out about yours.",
            "success": "They put it out. They put out some of next door as well. It's very quiet over there now.",
            "mild_success": "They come, they sniff, and they ask you where you'd get a machine like that. You say you can't imagine.",
            "mild_failure": "'You again,' says the tired firefighter.",
            "failure": "They trace it. They trace the first one as well. You get a leaflet each, and yours is longer.",
            "critical_failure": "They ask you to empty your pockets. The machine goes off.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"rep": {"neighbours": "-2"}},
        },
    ],
}
