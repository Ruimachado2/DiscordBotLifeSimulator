# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_dna_badger [family_chaos/dna_badger.py]: embrace_your_badger_side on a win (in 5 to 14 days)
# --- End of story links ---

# Follows embracing the badger side (family_dna_badger).

EVENT = {
    "id": "family_badger_cousins",
    "title": "The Badger Cousins",
    "once": True,
    "stages": ["young_adult", "adult"],
    "description": "Word of your twelve per cent has got round underground. There are three badgers on the doorstep with a suitcase, and the eldest is holding a printout of your DNA results. They've come to stay with family.",
    "after": {
        "event": "family_dna_badger",
        "option": "embrace_your_badger_side",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "options": [
        {
            "label": "Put them up in the garden",
            "description": "Family is family, stripes and all.",
            "critical_success": "They dig you a patio overnight, perfectly level, and unearth a tin of old coins in the process.",
            "success": "They settle in under the hedge. Your nan could not be happier.",
            "mild_success": "They stay the weekend and leave the lawn mostly where they found it.",
            "mild_failure": "The visit is nice. The lawn is now a series of holes.",
            "failure": "They invite more cousins. The garden is now a badger home with a washing line.",
            "critical_failure": "They move indoors, under your bed, and object to the alarm clock.",
            "money_gained": {"critical_success": "+S"},
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Visit their badger home",
            "key": "go_back_to_their_sett_with_them",
            "description": "See how the other twelve per cent lives.",
            "critical_success": "You're given the place of honour by the roots, a supper of very good worms you politely skip, and a family heirloom ring.",
            "success": "A warm, earthy evening of stories about great-uncle Brock. You feel you belong.",
            "mild_success": "You get in head first and see quite a lot of it that way.",
            "mild_failure": "You're too big for the second room and wait in the hall.",
            "failure": "You get stuck. They feed you through the entrance until Tuesday.",
            "critical_failure": "Their home falls down a little. You're now the cousin who broke it.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "checks": {"fitness": 1},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Explain you're mostly human",
            "description": "Eighty-eight per cent. It's a clear majority.",
            "critical_success": "They take it beautifully, and leave you a jar of honey 'for the human bit'.",
            "success": "They nod, pick up the suitcase and say the door is always open. It's a small door.",
            "mild_success": "They go, but send a card at Christmas.",
            "mild_failure": "They wait politely on the step for you to change your mind.",
            "failure": "They're deeply hurt. Your nan goes with them for a week.",
            "critical_failure": "They tell all the other badgers. Every lawn you ever own will be dug up.",
            "effects": {"stress": "-M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
