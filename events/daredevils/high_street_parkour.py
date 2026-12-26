# A parkour phase on the high street, mostly involving bus shelters.

EVENT = {
    "id": "dare_high_street_parkour",
    "title": "The Parkour Phase",
    "description": (
        "{name} has watched a lot of videos and is now 'into parkour'. The high street is "
        "the obstacle course: bus shelter, bike rack, the bank's very shiny railings, and a "
        "big gap between the chippy roof and the post office roof.\n\n"
        "A small audience has formed. One of them is the chippy owner, who looks worried."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Leap the roof gap",
            "description": "Chippy to post office. The big one.",
            "critical_success": "You fly the gap with a forward roll and land on the post office roof to a standing ovation. You're the talk of the town.",
            "success": "You clear the gap with room to spare. The audience screams. Your knees will recover.",
            "mild_success": "You make it, just, hanging off the gutter by your fingertips. They pull you up.",
            "mild_failure": "You make it halfway and grab a drainpipe. It holds, briefly.",
            "failure": "You fall into the gap and bounce off the chippy's bins on the way down.",
            "critical_failure": "The gap was bigger than it looked from the ground.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Leapt from the chippy roof to the post office and came up short",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Wall run up the bus shelter",
            "description": "Run up it, flip off it, look cool.",
            "critical_success": "You run up, flip off and land in a crouch. A bus full of people applauds.",
            "success": "A neat wall run and a decent landing. You look very cool indeed.",
            "mild_success": "You get up it, then climb down carefully. Still counts.",
            "mild_failure": "You run straight into the bus shelter. It wobbles. You wobble more.",
            "failure": "You go up, then down, then through the glass.",
            "critical_failure": "You flip off the bus shelter into the path of the number 12.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Did a backflip off a bus shelter in front of the number 12",
        },
        {
            "label": "Vault the bike rack",
            "description": "Start small. Bike racks are friendly.",
            "critical_success": "A flawless vault. A local dance group asks you to join them.",
            "success": "A nice clean vault. Your first proper move.",
            "mild_success": "A bit scrappy, but you're over and upright.",
            "mild_failure": "You catch a pedal and land in a bin.",
            "failure": "You get stuck in the bike rack and the fire brigade has to cut you out.",
            "critical_failure": "The fire brigade posts the photo online. It's their most popular post ever.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "Those 10K legs do the work. A nice clean vault, and you're not even out of breath.",
                    "critical_success": "You vault the rack, the bollard and the bus queue. Someone recognises your finishing sprint from the charity run.",
                    "failure": "Ten kilometres on the flat did not prepare you for this. The fire brigade has to cut you out.",
                },
            ],
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-S", "social": "-S"},
        },
        {
            "label": "Buy chips instead",
            "description": "The chippy owner looks relieved.",
            "critical_success": "The chippy owner is so relieved he gives you free chips for a month.",
            "success": "Lovely chips. The audience drifts off. Nobody falls off anything.",
            "mild_success": "Decent chips. Slightly soggy.",
            "mild_failure": "Your mates call it 'the chip-out'. It sticks.",
            "failure": "The chips are cold. And so is your reputation.",
            "critical_failure": "A seagull steals your chips. Your mates film it.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
