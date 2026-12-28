# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_bingo_jackpot [chases/bingo_jackpot.py]: grab_the_jar_and_leg_it (next day)
# May book:
#   chase_bingo_scooters_2 [chases/bingo_scooters_2.py]: any option except hand_back_the_money on a loss (next day)
# --- End of story links ---

# The bingo chase, part one (after chase_bingo_jackpot).

EVENT = {
    "id": "chase_bingo_scooters_1",
    "title": "Forty Mobility Scooters",
    "description": (
        "CHASE. They've been after you since last night. Forty pensioners on mobility "
        "scooters, top speed four miles an hour, in a tight wedge formation. They are "
        "relentless. They have flasks of tea. They do not need to sleep.\n\n"
        "Doris is at the front, and she's blowing a whistle."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Run for it",
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_a_chase"]},
                    "success": "This isn't your first chase. You pace yourself like an old hand and their batteries give out before your legs do. You're free.",
                    "failure": "You've done this before and you got cocky. They cut you off at the zebra crossing. You escape through a garden, scratched.",
                }
            ],
            "description": "Four miles an hour. You can do five, surely.",
            "critical_success": "You jog off, then run, then catch a bus. The scooters are left far behind. Doris shakes her fist at the bus. You're free.",
            "success": "You run until the whistle fades. Their batteries give out before your legs do. You're free.",
            "mild_success": "It takes all morning, but they need to charge their scooters. You slip away.",
            "mild_failure": "You get a stitch. Doris gains. You keep going, but they're still on your tail.",
            "failure": "They cut you off at the zebra crossing. You escape through a garden, scratched, and they follow.",
            "critical_failure": "A scooter runs over your foot. You hobble away and they follow at a steady four miles an hour.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "failure_followup": {"event": "chase_bingo_scooters_2", "in_days": 1},
        },
        {
            "label": "Hide in the garden centre",
            "description": "They'll stop for the plants. Everyone stops for the plants.",
            "critical_success": "They see the half-price geraniums and forget you entirely. You walk out of the back with a free tomato plant.",
            "success": "The scooters pile in after you, then get distracted by a sale. You sneak out.",
            "mild_success": "They stop for tea in the café. You get away while they argue about scones.",
            "mild_failure": "They block every exit with scooters and wait. You climb out over the compost.",
            "failure": "Doris spots you behind the gnomes. The chase moves on, through the gnomes.",
            "critical_failure": "You knock over the whole gnome display. The scooters close in. You run, covered in gnome.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "failure_followup": {"event": "chase_bingo_scooters_2", "in_days": 1},
        },
        {
            "label": "Settle up with Doris",
            "key": "hand_back_the_money",
            "description": "Whatever she says you owe for the jar. And the tea.",
            "critical_success": "You pay for the lot, jar included, and they're so touched they invite you to bingo next week. The chase is over and you have forty new grandparents.",
            "success": "You pay every penny she asks, plus interest. Doris accepts with a sniff. It's over.",
            "mild_success": "They take your money and give you a stern talking-to. It's over.",
            "mild_failure": "They take your money and your scarf. It's over, but you're cold.",
            "failure": "They take your money and run you over anyway, gently. It's over.",
            "critical_failure": "They take your money and tell the whole town. It's over, but the town isn't.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Get away in the car",
            "description": "Four wheels beat whatever that is.",
            "critical_failure": "You reverse straight into the pensioners.",
            "failure": "It won't start. Doris waits politely, then pounces.",
            "mild_failure": "You take a wrong turn and meet the pensioners head on.",
            "mild_success": "You get away with the handbrake on and the engine complaining.",
            "success": "You sail off. Doris shrinks in the mirror. You're free.",
            "critical_success": "Windows down, radio up, whistle fading. The finest getaway ever made.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_followup": {
                "event": "chase_bingo_scooters_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Swing away with three arms",
            "description": "Lamp posts, gutters, washing lines.",
            "critical_failure": "Each hand thinks another is holding on.",
            "failure": "Your hands disagree about which way to go.",
            "mild_failure": "You swing in a full circle, back to the pensioners.",
            "mild_success": "Two hands for the gutters, one to wave. You scrape clear.",
            "success": "You go hand over hand across the rooftops and lose the pensioners.",
            "critical_success": "A display so fine that people applaud. You're free and famous on your street.",
            "conditions": {
                "flags": ["mut_third_arm"],
            },
            "checks": {
                "fitness": 1,
            },
            "failure_followup": {
                "event": "chase_bingo_scooters_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Simply outrun them",
            "description": "You've been training for exactly this.",
            "critical_failure": "You trip on your own lace and the pensioners catches up.",
            "failure": "You go off far too fast and have to sit down.",
            "mild_failure": "You're quicker, but the pensioners knows a short cut.",
            "mild_success": "A hard run, and you're clear.",
            "success": "You leave the pensioners far behind, barely puffing.",
            "critical_success": "You're so fast that you lap the chase and cheer it on. Nobody can touch you.",
            "conditions": {
                "fitness": {
                    "min": 70,
                },
            },
            "difficulty": "easy",
            "checks": {
                "health": 1,
            },
            "failure_followup": {
                "event": "chase_bingo_scooters_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
    ],
}
