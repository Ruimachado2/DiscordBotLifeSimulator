# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_picket_line [geese/after_geese_picket_line.py]: join_them_for_ten_minutes on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Work: the geese have a picket line outside.

EVENT = {
    "id": "geese_picket_line",
    "title": "The Picket Line",
    "description": "The geese who deliver to your workplace are on strike. They've formed a picket across the door with placards reading 'MORE CRUSTS' and 'WE ARE NOT PIGEONS'.\n\nYou're due inside in two minutes.",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "options": [
        {
            "label": "Join them for ten minutes",
            "description": "Solidarity, with a placard.",
            "critical_success": "Your chant catches on, the dispute is settled by lunch and your boss thinks you brokered it. You get a bonus.",
            "success": "You wave a placard, make some friends and slip in once they break for seed cake.",
            "mild_success": "You're a bit late, but the pickets think well of you.",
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
            "label": "Cross the line",
            "description": "You've got work to do.",
            "critical_success": "You explain yourself so politely that they form an honour guard and let you through. Your boss is astonished.",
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
            "critical_success": "Crusts on Fridays, a pond break and no mention of pigeons. Both sides cheer you, and there's an envelope in it.",
            "success": "You find a deal everyone can live with. Your boss is impressed.",
            "mild_success": "Talks are adjourned, but the door is unblocked.",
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
