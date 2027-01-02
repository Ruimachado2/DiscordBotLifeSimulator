# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_icicle_of_doom [freak_accidents/after_freak_icicle_of_doom.py]: go_out_the_back_door on a loss (in 2 to 8 days)
# --- End of story links ---

# An enormous icicle has formed above the front door overnight.

EVENT = {
    "id": "freak_icicle_of_doom",
    "title": "The Icicle",
    "description": (
        "It froze hard overnight, and the leaky gutter has made something above the front door. "
        "It's about the size of a canoe and as sharp as a pencil. It drips, occasionally, onto "
        "the doormat, as if it's practising.\n\n"
        "{name} needs to go out. The icicle seems to know."
    ),
    "options": [
        {
            "label": "Knock it down with a broom",
            "description": "Stand well back. Well, back-ish.",
            "critical_success": "One swipe and it shatters into a thousand harmless sparkles. It's beautiful. The neighbours clap.",
            "success": "You whack it down and leap clear. It smashes on the step. You did it.",
            "mild_success": "It comes down in chunks. One bounces off your shoulder, but it's done.",
            "mild_failure": "The broom snaps and half the icicle drops. It only just misses your face.",
            "failure": "It comes down in one piece, right where you're standing.",
            "critical_failure": "It drops straight down, the way icicles do.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -30},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "deadly": "Skewered by an icicle on their own doorstep",
        },
        {
            "label": "Sprint out underneath it",
            "description": "It can't fall that fast.",
            "critical_success": "You're out and down the path before the icicle even notices. It drops on the doormat in frustration.",
            "success": "You sprint out. It drops a second behind you. Thrilling.",
            "mild_success": "You make it, but the shock sends you flat on your back on the icy path.",
            "mild_failure": "You slip on the step underneath it. It wobbles. You scramble clear, bruised.",
            "failure": "It falls just as you pass under it and clips you on the way down.",
            "critical_failure": "It was waiting for this.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -25},
            "deadly": "Raced an icicle out of the front door and lost",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_black_ice",
                                "option": "glide_with_style",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've skated this street before. You're out and gone a second before it drops.",
                    "failure": "The glide went to your head. It clips you on the way down.",
                },
            ],
        },
        {
            "label": "Go out the back door",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "season_winter_icy_pavement"}]},
                    "success": "You've done ice before. Small steps, arms out, out of the back door. Easy.",
                    "failure": "You've done ice before, and ice has beaten you before. You slip on the back step, under a second icicle.",
                }
            ],
            "description": "Let it melt in its own time.",
            "critical_success": "You go out the back and find a tenner frozen into the garden path. A good day.",
            "success": "You go out the back. Simple. Why do people overthink things?",
            "mild_success": "You go out the back and have to climb over the side gate. Fine.",
            "mild_failure": "The back door's frozen shut too. You're late for everything.",
            "failure": "You slip on the back step instead. There was an icicle there too.",
            "critical_failure": "You climb the gate and get stuck on top of it in front of the whole street.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Stay in until it thaws",
            "description": "Duvet, tea, no risk.",
            "critical_success": "A cosy day in. You read a whole book and feel completely restored.",
            "success": "A nice quiet day indoors. The icicle melts by teatime.",
            "mild_success": "A dull day in, but safe and warm.",
            "mild_failure": "You miss something important and spend the day fretting.",
            "failure": "The icicle doesn't melt. Neither does your boredom.",
            "critical_failure": "The icicle falls at teatime and takes the porch with it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Melt it with the forever-warm pebble",
            "description": "Warmth always wins.",
            "conditions": {"flags": ["forever_warm_pebble"]},
            "critical_success": "The icicle turns to a gentle warm rain. A small plant by the step flowers in January.",
            "success": "You hold the pebble up on a long spoon and the icicle drips politely away. You stroll out underneath.",
            "mild_success": "It melts, mostly. The last bit goes down your collar.",
            "mild_failure": "You drop the pebble in the porch gutter and spend ages fishing it out.",
            "failure": "The pebble melts the top first. The rest arrives all at once.",
            "critical_failure": "The pebble melts the icicle, the doormat and a neat hole in the step.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
    ],
}
