# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_grizelda_notes [demon/grizelda_notes.py]: get_them_arguing_about_who_s_pettier on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows demon_grizelda_notes, when "get_them_arguing_about_who_s_pettier" went badly.

EVENT = {
    "id": "after_demon_grizelda_notes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_grizelda_notes",
        "option": "get_them_arguing_about_who_s_pettier",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["demon_haunting"]},
    "title": "The Pettiness Final",
    "description": "Your idea of getting **Pib and a small grey cloud** to argue about who's pettier got badly out of hand. They haven't finished. A note on your pillow says a final round is needed, and you are the judge.",
    "options": [
        {
            "label": "Declare it a draw",
            "description": "Both of you are very small indeed.",
            "critical_success": "Each is so insulted on the other's behalf that they storm off together, and you find your lost earring.",
            "success": "They both sulk, quietly and elsewhere.",
            "mild_success": "They accept it, but one of them hides a single sock.",
            "mild_failure": "They both demand a rematch.",
            "failure": "They agree on one thing: that you are pettiest.",
            "critical_failure": "They each curse your toast, from different sides.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Set a petty task",
            "description": "First to annoy a parking meter wins.",
            "critical_success": "The whole high street is a little bit annoyed and you're left in peace for days. You find their forgotten winnings.",
            "success": "They're off doing tiny crimes somewhere else.",
            "mild_success": "They go, but keep sending reports.",
            "mild_failure": "The tiny crimes happen in your hall.",
            "failure": "Your laces are tied to the table as part of the contest.",
            "critical_failure": "Your name is signed to every single one of their complaints.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Admit you're pettier",
            "description": "Tell them about the biscuit incident.",
            "critical_success": "They're both so impressed by how long you've stayed angry that they bow and leave you a small blessing.",
            "success": "They agree you've got real talent and let you keep the peace.",
            "mild_success": "They're impressed, and ask for details until midnight.",
            "mild_failure": "The cloud has heard it before.",
            "failure": "Pib says it's amateur stuff and demonstrates on your shoes.",
            "critical_failure": "They start a fan club for your grudge, and it meets in your bathroom.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
        },
    ],
}
