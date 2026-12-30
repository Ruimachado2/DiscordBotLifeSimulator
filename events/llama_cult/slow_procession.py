# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_slow_procession [llama_cult/after_llama_slow_procession.py]: squeeze_past on a loss (in 2 to 8 days)
#   after_llama_slow_procession_well [llama_cult/after_llama_slow_procession_well.py]: squeeze_past on a win (in 2 to 8 days)
# --- End of story links ---

# Bartholomew's walk holds up the pavement.

EVENT = {
    "id": "llama_slow_procession",
    "title": "The Very Slow Procession",
    "description": "The cult is walking Bartholomew, the sacred llama, down your street. He stops at every gate. Thirty robed followers stop with him, and the pavement is entirely full. A spare lead dangles from the back of the group.",
    "faction": "cult",
    "options": [
        {
            "label": "Take the spare lead",
            "description": "Holding it makes you one of them. Everyone knows that.",
            "conditions": {"flags": ["-llama_follower"]},
            "critical_success": "Bartholomew sets off at a brisk trot for the first time in years, with you. You're a follower, and already a legend.",
            "success": "You walk the whole route with them and feel at home. You've joined the flock.",
            "mild_success": "Bartholomew tugs you into a hedge. They say that happens to all new members.",
            "mild_failure": "He refuses to move while you hold it. They take the lead back, and that's that.",
            "failure": "He sits on your foot. You're judged unready to join.",
            "critical_failure": "He eats the lead. There's nothing left to join with.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Offer him a carrot",
            "description": "One ordinary carrot, nothing fancy.",
            "critical_success": "He accepts it, hums and clears a path for you himself.",
            "success": "He munches it and steps aside.",
            "mild_success": "He takes it and moves over very slightly.",
            "mild_failure": "He inspects the carrot for a full quarter of an hour.",
            "failure": "He spits it back at you.",
            "critical_failure": "Too fine a carrot. The whole procession turns to stare at your vanity.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Squeeze past",
            "description": "Sideways, breathing in.",
            "critical_success": "You slip through like an eel and someone applauds.",
            "success": "Through you go without brushing a robe.",
            "mild_success": "Through, with a little fluff on you.",
            "mild_failure": "You get wedged between two acolytes and travel their way.",
            "failure": "You end up in a bush.",
            "critical_failure": "You bump Bartholomew. He remembers faces.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
        {
            "label": "Wait it out",
            "description": "They have to finish sometime.",
            "critical_success": "While waiting you get chatting to someone on the kerb and make a real friend of the afternoon.",
            "success": "You enjoy the sit down.",
            "mild_success": "It takes a while.",
            "mild_failure": "He stops at your gate and lies down.",
            "failure": "Night falls. He has moved one lamp post.",
            "critical_failure": "They assume you're waiting to be blessed and take turns.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
