# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_homemade_perfume [adolescence/homemade_perfume.py]: pour_it_down_the_drain on extreme failure (next day)
# --- End of story links ---

# The nosy neighbour investigates the roast dinner drains (adolescence/homemade_perfume.py).

EVENT = {
    "id": "neighbour_roast_drain_inquiry",
    "after": {
        "event": "rebel_homemade_perfume",
        "option": "pour_it_down_the_drain",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "conditions": {"cast": {"neighbour": "met"}},
    "title": "The Roast Dinner Inquiry",
    "description": (
        "The street still smells of Sunday lunch, and {neighbour} has opened an "
        "investigation. There is a clipboard, a chart of the drains and a jar "
        "labelled 'Evidence'.\n\n"
        "'Somebody poured something,' says {neighbour}, looking at you for much "
        "too long. 'You wouldn't know anything about mint, would you?'"
    ),
    "options": [
        {
            "label": "Own up",
            "conduct": "honest",
            "description": "It was you. It was the perfume.",
            "critical_success": "{neighbour} is so moved by your honesty that they close the case, frame the jar and tell the whole street you are a fine young chemist.",
            "success": "{neighbour} hears you out, stamps the file 'Solved' and admits they quite liked the smell.",
            "mild_success": "{neighbour} accepts your confession, but keeps the jar. Just in case.",
            "mild_failure": "{neighbour} makes you repeat it, slowly, while they write it all down.",
            "failure": "{neighbour} reads your confession aloud on the pavement. The whole street now calls you Gravy.",
            "critical_failure": "{neighbour} decides a confession that quick must be hiding something bigger, and opens four more cases, all about you.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "sets": {"cast": {"neighbour": "+2"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Blame the council",
            "conduct": "shifty",
            "description": "Something to do with the water, surely.",
            "critical_success": "{neighbour} marches to the town hall with the chart. The council, baffled, apologises and sends the whole street hampers.",
            "success": "{neighbour} has been waiting years for a reason to write to the council. You are forgotten at once.",
            "mild_success": "{neighbour} adds 'council?' to the chart. You are still on it, in smaller letters.",
            "mild_failure": "{neighbour} has already rung the council. The council said it was not them.",
            "failure": "{neighbour} produces the council's drain records and asks you to point to the mint. You cannot.",
            "critical_failure": "The man from the council is {neighbour}'s cousin. Between them they trace the smell to your bedroom window.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "sets": {"cast": {"neighbour": "+0"}},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
        {
            "label": "Join the investigation",
            "description": "Nobody suspects the assistant.",
            "critical_success": "You are such a good assistant that {neighbour} makes you Deputy and pins the whole thing on a very large, very guilty-looking pigeon.",
            "success": "You steer the inquiry gently away from your house. {neighbour} says you have a gift for this.",
            "mild_success": "You hold the clipboard all afternoon. The case goes cold, mostly because you keep losing the pages.",
            "mild_failure": "{neighbour} notices that you knew which drain to check first.",
            "failure": "You lean over the jar and say 'that's not how it smelled yesterday'. {neighbour} writes it down.",
            "critical_failure": "The perfume bucket falls out of your own shed while you are explaining that there is no bucket.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
        {
            "label": "Deny everything through the letterbox",
            "conduct": "shifty",
            "description": "No mint here. Never heard of it.",
            "critical_success": "Your denial is so calm and complete that {neighbour} apologises for troubling you and crosses your house off in red.",
            "success": "{neighbour} can prove nothing and goes to bother somebody else.",
            "mild_success": "{neighbour} leaves, but sniffs the letterbox on the way out.",
            "mild_failure": "Your breath smells of mint sauce. {neighbour} does not mention it. They just nod.",
            "failure": "{neighbour} camps on the pavement with a deckchair until you crack.",
            "critical_failure": "The letterbox traps your fingers mid-denial. {neighbour} takes your statement while you are stuck there.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"neighbour": "-1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
    ],
}
