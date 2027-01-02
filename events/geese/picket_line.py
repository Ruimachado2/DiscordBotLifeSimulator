# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_picket_line [geese/after_geese_picket_line.py]: join_them_for_ten_minutes on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Work: the geese have a picket line outside.

EVENT = {
    "id": "geese_picket_line",
    "title": "The Picket Line",
    "description": "The geese who deliver to your workplace are on strike. They're standing across the door with signs reading 'MORE CRUSTS' and 'WE ARE NOT PIGEONS'.\n\nYou're due inside in two minutes.",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "options": [
        {
            "label": "Join them for ten minutes",
            "description": "Show your support, with a sign.",
            "critical_success": "Your chant catches on, the argument is settled by lunch and your boss thinks you arranged it. You get a bonus.",
            "success": "You wave a sign, make some friends and sneak in when they stop to eat seed cake.",
            "mild_success": "You're a bit late, but the strikers think well of you.",
            "mild_failure": "You're very late. It's noticed.",
            "failure": "Your boss comes to the window just as you're chanting loudest.",
            "critical_failure": "You get carried away and lead the march through your own office.",
            "conduct": "kind",
            "choice_sets": {"rep": {"geese": "+2"}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "job_performance": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "performance_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-L"},
        },
        {
            "label": "Walk past them",
            "key": "cross_the_line",
            "description": "You've got work to do.",
            "critical_success": "You explain yourself so politely that they stand in two smart rows and let you through. Your boss is astonished.",
            "success": "You get in on time, with only a few hisses.",
            "mild_success": "You get in, minus a shoelace.",
            "mild_failure": "They hold you at the door until you're thoroughly late.",
            "failure": "You're turned back and spend the morning on the pavement.",
            "critical_failure_effects": {"stress": 30, "social": -20},
            "critical_failure": "They remember your face. Every delivery with your name on arrives trodden on, and nobody at work can do a thing.",
            "failure_sets": {"rep": {"geese": "-2"}},
            "checks": {"fitness": 1},
            "effects": {"job_performance": "+M"},
            "failure_effects": {"stress": "+M"},
            "performance_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-M"},
        },
        {
            "label": "Negotiate a settlement",
            "description": "Somebody has to.",
            "critical_success": "Crusts on Fridays, a pond break and no talk of pigeons. Both sides cheer you, and you get an envelope of money.",
            "success": "You find a deal everyone can live with. Your boss is impressed.",
            "mild_success": "The talks stop for now, but the door is clear.",
            "mild_failure": "You agree to something on your boss's behalf that you shouldn't have.",
            "failure": "Both sides end up cross with you.",
            "critical_failure": "You use the word 'pigeon'. The strike spreads to three more towns.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"job_performance": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+M"},
            "performance_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-L"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
    ],
}
