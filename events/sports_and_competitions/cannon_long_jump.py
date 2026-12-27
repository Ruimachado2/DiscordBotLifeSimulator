# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_cannon_encore [sports_and_competitions/cannon_encore.py]: climb_into_the_cannon on extreme failure or high failure or mild success or high success or extreme success (in 6 to 12 days)
# --- End of story links ---

# The Long Jump (Assisted)

EVENT = {
    "id": "sport_cannon_long_jump",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Long Jump (Assisted)",
    "description": (
        "At the village fête, a man with a moustache and a clipboard is "
        "running the 'Assisted Long Jump'. The assistance is a circus "
        "cannon. The landing pit is a paddling pool full of sponges, some distance away. Roughly.\n\n"
        "'Health and safety,' he says, tapping the cannon, 'is a state of mind.'"
    ),
    "options": [
        {
            "label": "Climb into the cannon",
            "description": "It's technically still a long jump.",
            "critical_success": "You fly perfectly over the fête, the tombola and the vicar, landing in the sponge pool with a perfect splash. World record, unofficial, unbeatable.",
            "success": "BOOM. You soar across the field and hit the sponges. The crowd roars. Your ears ring for a day, gloriously.",
            "mild_success": "You land just short of the pool, in a cake stall. The Victoria sponge breaks your fall. You're awarded a medal and a fork.",
            "mild_failure": "The cannon misfires and you drop out the front of it onto the grass with a sad little puff of smoke.",
            "failure": "You overshoot the pool by forty metres and land in the next field among some very surprised cows.",
            "critical_failure": "You're fired straight up. Everyone watches you go up. Everyone waits. You come down on the bouncy castle and burst it.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fired from a cannon at the village fête and landed in the next county",
            "sets": {"personality": {"daring": "+1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_rogue_umbrella"}]},
                    "success": "You've been airborne under a golf umbrella. You tuck in your elbows like a veteran and hit the sponges dead centre.",
                    "failure": "The golf umbrella was far gentler. You overshoot by forty metres into a field of surprised cows.",
                },
            ],
        },
        {
            "label": "Do a normal long jump",
            "description": "Legs. Sand. Dignity.",
            "critical_success": "You jump so far without the cannon that the man with the moustache quietly packs it away, ashamed.",
            "success": "A lovely clean jump and a red rosette. Who needs gunpowder?",
            "mild_success": "A decent jump, though you land on your bottom and the measure starts from there.",
            "mild_failure": "You run up, lose your nerve and step neatly into the sand pit like someone getting into a bath.",
            "failure": "You trip on the board and land face down in the sand. You find sand in places for a month.",
            "critical_failure": "You jump straight into the path of the cannon's next customer. You both land in the sponges. You both get a medal. You both need stitches.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Report the cannon to the council",
            "description": "Somebody's going to get hurt.",
            "critical_success": "The council arrives, confiscates the cannon and gives you a 'Community Guardian' badge. The moustache man is furious and very impressed.",
            "success": "The cannon is closed. A few people boo, more people quietly thank you.",
            "mild_success": "The council officer comes, looks at the cannon, has a go himself, and closes it after. Job done, sort of.",
            "mild_failure": "The council says the cannon has the right permit. It's laminated. You're booed.",
            "failure": "The council officer turns out to be the moustache man's brother. You're barred from the fête.",
            "critical_failure": "You're mistaken for the next volunteer, bundled into the cannon and fired. Into the duck pond. Alive, wet, furious.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_success": {"council": "+1"}},
        },
        {
            "label": "Hold the sponge pool steady",
            "description": "Volunteer catcher. What could go wrong?",
            "critical_success": "You catch a flying grandad clean out of the air. The crowd goes wild. He sends you a fruitcake every Christmas.",
            "success": "You keep the pool in place all day and everybody lands safely. Unsung hero of the fête.",
            "mild_success": "Fine, mostly, although you're soaked through with sponge water.",
            "mild_failure": "One jumper lands right on you. You're both fine. You're slightly flatter.",
            "failure": "A man in a cape comes down on top of you at speed. You see stars and his cape.",
            "critical_failure": "The whole cannon gets fired into the pool by mistake, and you were under it.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
    ],
}
