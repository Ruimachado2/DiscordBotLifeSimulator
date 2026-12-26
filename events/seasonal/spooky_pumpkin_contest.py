# The Pumpkin Carving Contest

EVENT = {
    "id": "season_spooky_pumpkin_contest",
    "season": "spooky",
    "weight": 2,
    "title": "Carve or Be Carved",
    "description": (
        "The village Halloween pumpkin carving contest is this weekend, and "
        "the stakes are high. Last year's winner still mentions it at "
        "every opportunity. The year before, someone cried.\n\n"
        "You have a knife, a pumpkin and one week until the judging. The "
        "October wind is howling. Your pumpkin seems to be watching you."
    ),
    "options": [
        {
            "label": "Carve a masterpiece",
            "description": "Fine detail. Tiny spoons. Total focus.",
            "critical_success": "Your pumpkin portrait of a howling wolf under the moon is so beautiful that the judges weep. You win first prize and the pumpkin goes to a museum.",
            "success": "Your carving is elegant, spooky and clearly the best in the hall. You take home the first-prize rosette and gloat quietly.",
            "mild_success": "Your pumpkin is lovely but the candle inside makes the face look mildly confused. You get a respectable third place.",
            "mild_failure": "You carve for nine hours and your masterpiece collapses inward like a sad soufflé. You enter it anyway as 'Abstract'.",
            "failure": "Your knife slips and your spooky skull turns into a lopsided smiley face. The judges call it 'brave'. You come last.",
            "critical_failure": "You carve so intensely you nick your thumb, then set your fringe alight with the judging candle. Your pumpkin wins nothing. Your eyebrows leave you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
        {
            "label": "Grow a giant pumpkin",
            "description": "Size matters. Buy the special fertiliser.",
            "critical_success": "Your pumpkin grows so huge it has to be delivered on a lorry. It wins every prize, gets its own newspaper headline and the village names a road after it.",
            "success": "Your pumpkin is enormous. It takes four neighbours to roll it into the hall, and it wins the 'Biggest Gourd' prize by a mile.",
            "mild_success": "Your pumpkin is big, but someone else's is slightly bigger. You win second prize and a free bag of compost.",
            "mild_failure": "Your pumpkin grows huge, then rolls down the hill the night before the contest. You find it in a duck pond, bobbing proudly.",
            "failure": "The fertiliser makes the weeds grow instead. Your pumpkin is the size of a tennis ball, surrounded by a jungle.",
            "critical_failure": "The pumpkin grows so big it crushes your garden shed. Then the ground beneath it gives way. You now have a pumpkin in a sinkhole.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Carve the judge's face",
            "description": "Flattery is a valid artistic choice.",
            "critical_success": "Your pumpkin portrait of the head judge is so flattering that they frame a photo of it. You win first prize, and a lifetime invitation to their Christmas parties.",
            "success": "The judge sees their own face glowing in candlelight and goes pink with delight. Suspiciously, you win.",
            "mild_success": "The judge loves it, but the other judges notice and award it 'Most Shameless'. It's still a prize.",
            "mild_failure": "You accidentally carve the wrong judge. The one you carved is delighted. The one in charge is offended.",
            "failure": "Your pumpkin makes the judge look like a melting potato. They stare at it for a long time. You are not invited back next year.",
            "critical_failure": "The candle inside makes the judge's pumpkin face look evil, and their child screams. The whole village now believes you have a grudge.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Make pumpkin soup instead",
            "description": "Contests are stressful. Soup is not.",
            "critical_success": "Your pumpkin soup is so good the judges abandon the contest to queue for a bowl. They invent a new prize just for you.",
            "success": "You skip the contest, make a huge pot of spiced soup and share it with friends on a cold October night. Bliss.",
            "mild_success": "The soup is nice, though a little too heavy on the cinnamon. Everyone eats it politely and says it's 'festive'.",
            "mild_failure": "The soup is fine, but you forgot to take the seeds out. It's crunchy. Very crunchy.",
            "failure": "The soup boils over and coats your kitchen in orange. You find pumpkin on the ceiling until spring.",
            "critical_failure": "Your soup bubbles, glows and forms what looks a lot like a face. It whispers 'more salt'. You move out for the weekend.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
