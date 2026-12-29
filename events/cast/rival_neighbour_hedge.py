# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_arch_nemesis [cast/arch_nemesis.py]: move_house on high failure (in 1 to 3 days)
# --- End of story links ---

# Living next door to the rival, part one: the hedge.

EVENT = {
    "id": "cast_rival_neighbour_hedge",
    "faction": "neighbours",
    "title": "The Hedge War",
    "description": (
        "Living next door to {rival} is going about as well as you'd think. This morning "
        "your shared hedge has been clipped into the shape of a large, smug copy of "
        "{rival}, giving a thumbs-up straight into your bedroom.\n\n"
        "{rival} is on the other side of it, holding the shears and waving."
    ),
    "conditions": {"cast": {"rival": "met"}, "flags": ["rival_neighbour"]},
    "after": {
        "event": "cast_arch_nemesis",
        "option": "move_house",
        "outcome": "failure",
        "in_days": [1, 3],
    },
    "options": [
        {
            "label": "Clip your side back",
            "description": "Your hedge, your art.",
            "critical_success": "Overnight you turn your side into a swan so fine that people queue to see it. {rival} studies it for an hour and lays down the shears.",
            "success": "You clip your side into a very rude-looking duck. {rival} can see it from the sofa. Honours to you.",
            "mild_success": "Your side comes out roughly square. It's neat, and it annoys {rival}, which will do.",
            "mild_failure": "Your side comes out looking like a second, smaller {rival}. They're delighted.",
            "failure": "You cut too far and the whole hedge falls on your own flower bed. {rival} offers you advice on planting.",
            "critical_failure": "You clip straight through the cable for your own internet. {rival}, whose internet is fine, watches with a cup of tea.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-1"}},
            "critical_success_sets": {"flags": ["-rival_neighbour"]},
        },
        {
            "label": "Agree some ground rules",
            "description": "Over the fence. Calmly.",
            "critical_success": "You and {rival} draw up a treaty on the back of a seed packet and both stick to it. It's the quietest street in town. You've made your peace with living here.",
            "success": "After a long talk, you agree: no faces in the hedge and no drums after nine. {rival} keeps to it.",
            "mild_success": "You agree on one rule, about the bins. Somehow it holds, and the rest of the war fizzles out.",
            "mild_failure": "{rival} agrees to everything, then hands you their own list of forty-one rules.",
            "failure": "The talks break down over who owns a single leaf. It's now with a solicitor.",
            "critical_failure": "You lean on the fence to make your point and it collapses. You now share one garden with {rival}.",
            "checks": {"social": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "effects": {"stress": "-L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-rival_neighbour"], "cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Build a very tall fence",
            "description": "Out of sight, out of mind. Not cheap.",
            "critical_success": "The fence is magnificent. You don't see {rival} again, except once, on stilts, and then they give up and move.",
            "success": "The fence goes up and the waving stops. You can sit in your own garden again.",
            "mild_success": "The fence is up, though {rival} has already drilled a small hole in it.",
            "mild_failure": "The fence is a foot shorter than {rival}. They rest their chin on it.",
            "failure": "{rival} paints a huge picture of their own face on your side of the fence before it's even dry.",
            "critical_failure": "The fence blows over in the night, straight through your greenhouse. {rival} takes photographs.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-M"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["-rival_neighbour"]},
        },
        {
            "label": "Keep the curtains shut",
            "description": "A hedge can't hurt you if you can't see it.",
            "critical_success": "You enjoy a cosy week in the dark and read three books. {rival} gets bored and clips the face into a plain box.",
            "success": "With the curtains shut it's really quite peaceful in here.",
            "mild_success": "You cope, though you can feel the thumbs-up through the fabric.",
            "mild_failure": "You peek. It has grown a second thumb.",
            "failure": "A week in the dark does nothing for your mood, and {rival} keeps knocking to ask if you're all right.",
            "critical_failure": "You miss a parcel, a birthday and the bin lorry. {rival} signs for the parcel and keeps it.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
