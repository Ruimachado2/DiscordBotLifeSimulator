# The Ignored Bed

EVENT = {
    "id": "pet_ignored_bed",
    "conditions": {"pets": {"min": 1}},
    "title": "The Ignored Bed",
    "description": (
        "You have bought {pet} a luxurious orthopaedic bed with memory foam and a removable cover. "
        "{pet} has ignored it completely and is sitting very smugly in the cardboard box it came in.\n\n"
        "The box is now the best thing in the house."
    ),
    "options": [
        {
            "label": "Surrender to the box",
            "description": "Accept the cardboard.",
            "critical_success": "{pet} is delighted and treats the box as a palace. You find a second box and it moves in with you both, in a peaceful way.",
            "success": "{pet} lives in the box with great contentment. You use the bed as a very good cushion.",
            "mild_success": "{pet} likes the box and uses the bed to sit on the box. It seems fair.",
            "mild_failure": "The box falls apart after two days. {pet} blames you.",
            "failure": "The box gets soggy and {pet} sulks in the corner. You have no bed and no box.",
            "critical_failure": "You step on the box in the night and flatten {pet}'s home. The grudge is long and quiet.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Lure {pet} onto the bed",
            "description": "Treats, patience, a tiny bit of trickery.",
            "critical_success": "{pet} climbs on, circles three times and falls asleep with a great sigh. The box is quietly recycled.",
            "success": "A pile of treats does the job. {pet} sleeps on the bed that night and pretends it was always the plan.",
            "mild_success": "{pet} sits on the bed for ten minutes, then goes back to the box. Progress, of a kind.",
            "mild_failure": "{pet} takes the treats and ignores the bed. You eat the leftover treat yourself.",
            "failure": "The bed becomes a bowl of crumbs. {pet} is not tempted.",
            "critical_failure": "{pet} decides the bed is where the treats get thrown away. It is a long fortnight of crumbs.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "+XS", "happiness": "+S"},
        },
        {
            "label": "Sit in the bed yourself",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "pet_armchair_claim"}]},
                    "success": "{pet} took your chair, so you take their bed. A delicious hour's nap. {pet} watches from the box with open scorn.",
                    "failure": "Revenge for the armchair backfires. The bed is not designed for humans, and your back lets you know.",
                }
            ],
            "description": "It looks very comfy.",
            "critical_success": "The bed is wonderful. Your back has not felt this good in years, and {pet} sits next to you out of jealousy.",
            "success": "You nap in the bed for an hour. {pet} watches from the box with open scorn.",
            "mild_success": "It is comfy but you are too big for it. You keep half your legs out.",
            "mild_failure": "You get stuck, and {pet} has to watch while you work yourself out.",
            "failure": "The bed is not designed for humans. Your back lets you know.",
            "critical_failure": "The cover rips down the middle. {pet} gets a perfect view of the whole event.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"health": "+S", "stress": "-S"},
        },
        {
            "label": "Return the bed",
            "description": "Customer service awaits.",
            "critical_success": "The shop gives you a full refund and a free dog treat, and the manager apologises for 'the cardboard shortfall'.",
            "success": "You get your money back with only a short lecture on the return policy.",
            "mild_success": "You get a voucher. It is for a shop you never visit.",
            "mild_failure": "The shop will only offer store credit, and the receipt has faded.",
            "failure": "You queue for an hour and get turned away. {pet} is still in the box at home, smug.",
            "critical_failure": "The shop will not take it back because {pet} has left hair on it. You carry it home in the rain.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "stress": "+S"},
        },
    ],
}
