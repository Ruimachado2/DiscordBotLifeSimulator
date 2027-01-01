# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_bouncy_castle_launch [freak_accidents/after_freak_bouncy_castle_launch.py]: throw_a_rope_to_the_vicar on a win (in 2 to 8 days)
#   after_freak_bouncy_castle_launch_badly [freak_accidents/after_freak_bouncy_castle_launch_badly.py]: throw_a_rope_to_the_vicar on a loss (in 2 to 8 days)
# --- End of story links ---

# A bouncy castle at a summer fete comes loose with you inside.

EVENT = {
    "id": "freak_bouncy_castle_launch",
    "title": "The Castle Takes Flight",
    "description": (
        "The church fete is going lovely until a gust of wind gets under the bouncy castle. "
        "The pegs pop out one by one, like buttons on a tight coat. {name} is inside it, mid-bounce, "
        "and the castle is now gently leaving the ground.\n\n"
        "The vicar is running after it with a tent peg and a prayer."
    ),
    "options": [
        {
            "label": "Jump out over the side",
            "description": "It's still fairly low. Fairly.",
            "critical_success": "You somersault out and land perfectly on the tombola. You win a bottle of bubble bath, too.",
            "success": "You leap out onto the grass and roll. Grass-stained and alive.",
            "mild_success": "You fall out more than jump, but it's onto the cake stall, so it's soft.",
            "mild_failure": "You jump a bit late and land hard by the coconut shy.",
            "failure": "You jump very late, from very high, onto the car park.",
            "critical_failure": "You bounce once more, very high, out of the castle and out of the fete.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Bounced out of a flying bouncy castle at the church fete",
        },
        {
            "label": "Bounce it back down",
            "description": "Bounce hard on the side nearest the ground and tip it home.",
            "critical_success": "You bounce it neatly back onto its pegs. The vicar weeps. You're given lifetime free bounces.",
            "success": "A few big bounces and it settles back onto the field. You're a hero of the parish.",
            "mild_success": "It lands, lopsided, in the duck pond. Close enough.",
            "mild_failure": "You bounce wrong and it flips, with you rattling round inside.",
            "failure": "It tips, rolls and bounces across two fields with you inside like a pea.",
            "critical_failure": "You bounce so well it gains height.",
            "checks": {"fitness": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Tried to steer a bouncy castle and steered it into the sky",
        },
        {
            "label": "Lie flat and wait",
            "description": "It'll come down. They always come down.",
            "critical_success": "It drifts gently down onto the village green, right next to the ice cream van.",
            "success": "It floats for a bit and lands softly in a field. You walk home with a story.",
            "mild_success": "It lands in a farmyard. The cows are unimpressed but you're fine.",
            "mild_failure": "It lands on a hedge and pops. You fall out into the brambles.",
            "failure": "It lands on a barn roof. Getting down is the hard part.",
            "critical_failure": "It lands on the motorway and you have to explain it to a policeman.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_balloon_bunch_lift"}]},
                    "success": "You've left the ground by accident before, with sixty balloons. You lie back, enjoy the view and land softly.",
                    "failure": "The balloons brought you down more politely. This lands on a barn roof.",
                },
            ],
        },
        {
            "label": "Throw a rope to the vicar",
            "description": "There's a rope. There's a vicar. Join them.",
            "critical_success": "The vicar, the Women's Institute and a tractor drag you back down. The fete is the best in years.",
            "success": "The vicar catches the rope and the whole fete helps pull you down. Tea all round.",
            "mild_success": "The vicar catches it and is towed along until help arrives. You both get down.",
            "mild_failure": "The vicar catches the rope and falls in the trifle. You come down eventually.",
            "failure": "You miss the vicar and lasso the raffle table.",
            "critical_failure": "You lasso the vicar, who now floats with you, saying words that are repeated at every coffee morning since.",
            "critical_failure_effects": {"social": -30},
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
