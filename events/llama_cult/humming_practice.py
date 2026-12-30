# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_humming_practice [llama_cult/after_llama_humming_practice.py]: drown_it_out on a loss (in 2 to 8 days)
#   after_llama_humming_practice_well [llama_cult/after_llama_humming_practice_well.py]: drown_it_out on a win (in 2 to 8 days)
# --- End of story links ---

# The cult rehearses its hum, loudly for such a humble group.

EVENT = {
    "id": "llama_humming_practice",
    "title": "The Hum Through the Wall",
    "description": "A low, steady hum is coming from somewhere nearby. It has been going for two hours. You follow it to the community garden, where a ring of beige robes is practising. One of them shuffles up to make a gap.",
    "faction": "cult",
    "options": [
        {
            "label": "Step into the gap and hum",
            "description": "This isn't just a singalong. You'd be joining.",
            "conditions": {"flags": ["-llama_follower"]},
            "critical_success": "Your hum is so modest and true that the ring goes quiet to hear it. You're a follower of the Lesser Llama now.",
            "success": "You hum, they beam, and by the end you belong to the flock.",
            "mild_success": "You hum slightly flat. They like you for it, and you're in.",
            "mild_failure": "You lose the note and the nerve, and slip away before anyone writes your name down.",
            "failure": "You burst into harmony. Far too showy. The gap closes.",
            "critical_failure": "Your hum sets off every dog for a mile. The ring asks you never to join.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Ask them to hum more quietly",
            "description": "Politely.",
            "critical_success": "They're thrilled to be asked to be humbler and fall utterly silent.",
            "success": "They turn it down and thank you for the lesson.",
            "mild_success": "It gets quieter, but higher.",
            "mild_failure": "They agree, then hum about having agreed.",
            "failure": "They hum at you instead, directly.",
            "critical_failure": "They move practice to right outside your window so you can tell them when it's right.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Drown it out",
            "description": "Saucepan lids at the ready.",
            "critical_success": "Your lid solo is magnificent. The neighbourhood cheers and the robes retire for the night.",
            "success": "They give up and pack away their cushions.",
            "mild_success": "A noisy draw.",
            "mild_failure": "They incorporate your clanging into the piece.",
            "failure": "Somebody else complains, about you.",
            "critical_failure": "You dent both lids and they offer a short prayer for your manners.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Put cotton wool in your ears",
            "description": "Outlast them.",
            "critical_success": "You sleep magnificently and wake to find they've left you a thank-you for your patience.",
            "success": "You get a decent night's rest.",
            "mild_success": "You can still feel it in your teeth.",
            "mild_failure": "One bit of cotton wool goes too far in.",
            "failure": "The hum gets in anyway. You're awake until dawn.",
            "critical_failure": "You wake up humming and can't stop for two days.",
            "effects": {"health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
