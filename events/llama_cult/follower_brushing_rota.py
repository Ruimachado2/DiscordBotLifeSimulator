# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_follower_brushing_rota [llama_cult/after_llama_follower_brushing_rota.py]: swap_turns_with_someone_keen on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A follower's turn to brush Bartholomew.

EVENT = {
    "id": "llama_follower_brushing_rota",
    "title": "Your Name on the Brushing Rota",
    "description": "The rota on the hall wall says it's your turn to brush Bartholomew. He has been rolling in something. He is standing very still and looking at you as if he's done you a favour.",
    "faction": "cult",
    "conditions": {"flags": ["llama_follower"]},
    "options": [
        {
            "label": "Brush him properly",
            "description": "Start at the neck. Mind the spot behind his ear.",
            "critical_success": "He hums so loudly the windows rattle. Nobody has ever brushed him like it.",
            "success": "He comes up gleaming, modestly. The flock is pleased.",
            "mild_success": "One side looks lovely.",
            "mild_failure": "He keeps turning so you do the same bit again and again.",
            "failure": "He leans on you until you're flat.",
            "critical_failure": "You brush him into something glamorous. The elders are horrified.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
        {
            "label": "Swap turns with someone keen",
            "description": "Somebody always wants it.",
            "critical_success": "Your swap is so tactful that two people thank you for the honour.",
            "success": "A happy swap all round.",
            "mild_success": "They'll do it if you take their biscuit duty.",
            "mild_failure": "Nobody's keen. You brush him anyway, sulkily.",
            "failure": "Your swap breaks the rota. There is a meeting.",
            "critical_failure": "You're written down for every Thursday until further notice.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just sit with him",
            "description": "No brush. Company is humble.",
            "critical_success": "He rests his head on you and the whole week's troubles drain away.",
            "success": "A quiet, lovely hour.",
            "mild_success": "Pleasant, if smelly.",
            "mild_failure": "He falls asleep on your leg.",
            "failure": "He sneezes on you at length.",
            "critical_failure": "He eats your sleeve and the elders say you let him.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Hand back the brush and leave the flock",
            "description": "You're done. Say so kindly.",
            "critical_success": "They hug you goodbye and give you the brush as a keepsake of good times. You're no longer a follower.",
            "success": "They understand. You leave on good terms.",
            "mild_success": "An awkward goodbye, but it is one. You've left.",
            "mild_failure": "There are long faces, and you leave under them.",
            "failure": "Bartholomew watches you go and some of them cry. You're out, feeling rotten.",
            "critical_failure": "You leave amid tutting, and your toast lands butter-side down. Still, you're out.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-llama_follower"]},
            "failure_sets": {"flags": ["-llama_follower"]},
        },
    ],
}
