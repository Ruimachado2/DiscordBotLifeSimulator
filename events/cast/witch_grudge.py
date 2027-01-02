# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_witch_grudge [cast/after_cast_witch_grudge.py]: hide_behind_a_mirror on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A witch who has had enough.

EVENT = {
    "id": "cast_witch_grudge",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "form": "human",
        "cast": {"witch": {"max": -2}},
        "flags": ["-witch_powers"],
    },
    "weight": 3,
    "title": "{witch} Has a List",
    "description": (
        "{witch} is standing at your gate with her wand out and a long list in "
        "her other hand. Your name is on it, underlined twice.\n\n"
        "'I've been very patient,' she says, which is not how anyone else "
        "remembers it."
    ),
    "options": [
        {
            "label": "Apologise for everything",
            "description": "Including things you haven't done yet.",
            "critical_success": "Your apology is so thorough that she cries, tears up the whole list and stays for cake.",
            "success": "She crosses your name off. Lightly, in pencil.",
            "mild_success": "She accepts, on condition that you trim her hedge.",
            "mild_failure": "You apologise for the wrong thing and she adds it to the list.",
            "failure": "She doesn't believe a word of it. One flick, and you're a frog.",
            "critical_failure": "You giggle halfway through. You're a very small frog before you've finished.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"witch": "+2"}},
            "high_failure_sets": {"form": "frog"},
            "critical_failure_sets": {"form": "frog"},
        },
        {
            "label": "Hide behind a mirror",
            "description": "It works on some things.",
            "critical_success": "The spell bounces back and gives her a lovely new hairstyle. She's thrilled and forgets why she came.",
            "success": "The spell bounces off the mirror into a flower bed. She says it's a draw.",
            "mild_success": "The mirror cracks, but you come through it unchanged.",
            "mild_failure": "The mirror is too small. Your left foot is webbed until the weekend.",
            "failure": "She aims round the side. Ribbit.",
            "critical_failure": "It's a magnifying mirror. The spell arrives twice as strong, and you're a frog.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"happiness": "-M"},
            "high_failure_sets": {"form": "frog"},
            "critical_failure_sets": {"form": "frog"},
        },
        {
            "label": "Run for it",
            "description": "She has a broom, but you have legs.",
            "critical_success": "You clear three fences and lose her in the garden centre. You've never felt so alive.",
            "success": "You outrun her. She shouts that it isn't over.",
            "mild_success": "You get away, minus one shoe.",
            "mild_failure": "She catches up, but she's so out of breath that she only manages a small curse. Your socks are damp all day.",
            "failure": "Brooms are quicker than legs. She turns you into a frog mid-stride.",
            "critical_failure": "You run straight into her. She doesn't even need to aim.",
            "checks": {"health": 1},
            "effects": {"health": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": {"cast": {"witch": "-1"}},
            "high_failure_sets": {"form": "frog"},
            "critical_failure_sets": {"form": "frog"},
        },
    ],
}
