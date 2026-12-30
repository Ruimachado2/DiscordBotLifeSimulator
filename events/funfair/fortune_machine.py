# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_something_round [funfair/something_round.py]: ask_the_machine on a win (in 2 days)
# --- End of story links ---

# The Wax Lady Taps Her Fingers

EVENT = {
    "id": "fair_fortune_machine",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Wax Lady Taps Her Fingers",
    "description": (
        "At the back of the penny arcade stands a fortune machine: a wax lady in a shawl "
        "behind smeared glass. She is not plugged in. She is tapping her fingers."
    ),
    "options": [
        {
            "key": "ask_the_machine",
            "label": "Drop in a coin",
            "description": "Ask what's coming.",
            "critical_success": "She winks, hands you a gold-edged ticket reading SOMETHING ROUND IS COMING, and gives you your coin back with interest.",
            "success": "The ticket says SOMETHING ROUND IS COMING. She looks pleased for you.",
            "mild_success": "The ticket says SOMETHING ROUND IS COMING, probably. The ink is smudged.",
            "mild_failure": "The ticket is blank. She shrugs inside her shawl.",
            "failure": "The ticket says OH DEAR and nothing else.",
            "critical_failure": "She reads your ticket first, winces, and pulls down a little blind.",
            "money_gained": {"critical_success": "+XS"},
            "effects": {"money": "-XS", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "fair_something_round"}]},
                    "success": "The ticket says SOMETHING ROUND IS COMING. She doesn't quite meet your eye. She remembers the cheese.",
                    "failure": "The ticket says OH DEAR. Last time she at least gave you a shape.",
                },
            ],
        },
        {
            "label": "Tell her fortune",
            "description": "Turn the tables.",
            "critical_success": "You predict she'll get a new shawl. A man arrives with one. She has not stopped looking at you with awe.",
            "success": "She listens carefully and prints a ticket that says THANK YOU.",
            "mild_success": "She hears you out, but seems to have heard better.",
            "mild_failure": "She yawns, which wax should not do.",
            "failure": "She prints a long ticket of corrections.",
            "critical_failure": "She prints your most embarrassing moment on a ticket, and it keeps coming out for anyone to read.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Unplug her to be safe",
            "description": "Find the plug.",
            "conditions": {"personality": {"curious": {"min": 1}}},
            "critical_success": "There is no plug, only a neat drawer of old coins that she nudges towards you. You feel you have passed a test.",
            "success": "There's no plug. There is, however, a very good view of how her fingers don't work.",
            "mild_success": "You find a bit of string and learn nothing, contentedly.",
            "mild_failure": "The attendant catches you behind the cabinet and you have to pretend you're looking for your glove.",
            "failure": "She raps on the glass so hard that the whole arcade looks round.",
            "critical_failure": "You break a panel. The arcade wants it replaced, and she watches you hand over the money.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
        },
        {
            "label": "Play the penny pushers",
            "description": "Leave the lady be.",
            "critical_success": "The whole shelf goes. It sounds like a dustbin of treasure and you need both pockets.",
            "success": "A satisfying little avalanche of coppers, and a plastic keyring.",
            "mild_success": "You break even, more or less, and have a nice time.",
            "mild_failure": "One coin hangs over the edge for ever.",
            "failure": "You feed it everything in your pockets. The shelf does not move.",
            "critical_failure": "You nudge the machine, the alarm goes off, and the whole arcade watches you be told off.",
            "difficulty": "hard",
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
