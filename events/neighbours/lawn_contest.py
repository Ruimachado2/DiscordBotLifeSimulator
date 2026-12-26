# Lawn in Bloom

EVENT = {
    "id": "neighbour_lawn_contest",
    "stages": ["adult", "senior"],
    "title": "Lawn in Bloom",
    "description": (
        "The street's 'Lawn in Bloom' contest is on Saturday. Your "
        "neighbour Gerald has won for eleven years. Last night you saw him "
        "creeping round your garden with a bucket of snails.\n\n"
        "The snails are now on your lawn. They're wearing tiny backpacks. "
        "Gerald denies everything, with a smile."
    ),
    "options": [
        {
            "label": "Out-garden him",
            "description": "Three days. One lawn. No sleep.",
            "critical_success": "Your lawn is so perfect the judges lie down on it. You win, and Gerald quietly hands over his trophy.",
            "success": "You win by a blade of grass. Gerald shakes your hand, then goes home and cries into his petunias.",
            "mild_success": "You come second. Gerald wins again, but this time he looks worried.",
            "mild_failure": "You water the lawn so much it becomes a bog. A duck moves in.",
            "failure": "You use the wrong fertiliser. The grass turns bright blue and the judges are frightened.",
            "critical_failure": "Your lawnmower runs away down the hill and mows Gerald's lawn into the shape of a rude word. He wins on sympathy.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
        },
        {
            "label": "Recruit the snails",
            "description": "Win them over. Snails can be turned.",
            "critical_success": "The snails switch sides and eat Gerald's prize roses overnight. You win, and keep the snails as an elite squad.",
            "success": "You feed the snails lettuce and they go home to Gerald's garden. His lawn is a disaster. Revenge is slow but sweet.",
            "mild_success": "Half the snails switch sides. It's a snail civil war. Both lawns look a bit sad.",
            "mild_failure": "The snails take your lettuce and stay put. They're eating your hostas now too.",
            "failure": "Gerald sends more snails. Bigger ones. One of them is the size of a cat.",
            "critical_failure": "The snails form a union and demand better lettuce. They picket your front door in tiny hats.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Report Gerald to the judges",
            "description": "Sabotage is cheating.",
            "critical_success": "The judges search Gerald's shed and find eleven years of snail invoices. He's banned for life and you win by default.",
            "success": "Gerald is disqualified and the snails are rehomed. You come a very respectable third.",
            "mild_success": "Gerald gets a warning and a small fine. You feel better, mostly.",
            "mild_failure": "The judges are Gerald's cousins. They're 'looking into it' over tea at Gerald's.",
            "failure": "Gerald produces a snail lawyer. Nobody's sure what that means, but you lose.",
            "critical_failure": "The judges disqualify you for 'excessive snails on lawn'. Gerald is given a medal for honesty.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Pave the whole lawn",
            "description": "No lawn, no problem.",
            "critical_success": "The patio is gorgeous. The judges create a new 'Best Patio' prize on the spot, just for you.",
            "success": "You'll never mow again. You sit on your patio and watch Gerald sweat over his lawn. Bliss.",
            "mild_success": "The patio is nice but it gets very hot. You fry an egg on it once.",
            "mild_failure": "The paving is wonky. Your chairs slide gently into the hedge.",
            "failure": "The snails love the patio. They're everywhere now, sunbathing.",
            "critical_failure": "The builders pave over your bike by mistake. It's part of the patio now.",
            "checks": {"stress": -1},
            "effects": {"money": "-M", "stress": "-L"},
            "money_lost": {"critical_failure": "-L"},
        },
    ],
}
