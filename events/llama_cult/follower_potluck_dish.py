# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_follower_potluck_dish [llama_cult/after_llama_follower_potluck_dish.py]: sneak_in_something_spectacular on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A follower has to bring a dish.

EVENT = {
    "id": "llama_follower_potluck_dish",
    "title": "It's Your Turn for the Big Dish",
    "description": "The potluck is tomorrow and you're down for the main dish. The rules are on a laminated card: nothing flashy, nothing expensive, and nothing shaped like the llama. Someone tried. We don't talk about it.",
    "faction": "cult",
    "conditions": {"flags": ["llama_follower"]},
    "options": [
        {
            "label": "Make a plain casserole",
            "description": "Proudly unremarkable.",
            "critical_success": "It is so perfectly ordinary that the elders ask for the recipe in hushed voices.",
            "success": "Seconds all round, politely.",
            "mild_success": "It gets eaten.",
            "mild_failure": "It's a bit too tasty, and people give you looks.",
            "failure": "It welds itself to the dish.",
            "critical_failure": "It's raw in the middle and the flock is unwell, humbly.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Bring a bag of dry crackers",
            "description": "Can't get humbler than that.",
            "critical_success": "Such daring plainness. You're praised in the closing hum.",
            "success": "They're received with deep respect.",
            "mild_success": "Respectable, if hard to swallow.",
            "mild_failure": "Someone says they're a bit much on the salt.",
            "failure": "They're stale even by cult standards.",
            "critical_failure": "They're cheese flavoured. There are gasps.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sneak in something spectacular",
            "description": "Three tiers. Sparklers.",
            "critical_success": "They're appalled, then they taste it, then they ask if there's any more.",
            "success": "A few eat it behind the curtain and thank you in whispers.",
            "mild_success": "One slice goes. It's eaten guiltily.",
            "mild_failure": "It's covered with a tea towel for modesty.",
            "failure": "The sparklers set off the alarm.",
            "critical_failure": "Bartholomew eats all three tiers and is ill on the elders.",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Say you won't be bringing anything, ever",
            "description": "Skip the potluck and leave the flock.",
            "critical_success": "They declare it the humblest dish of all, nothing, and wave you off fondly. You're no longer a follower.",
            "success": "You part as friends. You've left the flock.",
            "mild_success": "They put someone else on the card and cross you off it.",
            "mild_failure": "They ring twice about the casserole before accepting that you've gone.",
            "failure": "The flock goes hungry and remembers who did it. You're out.",
            "critical_failure": "A small wooden llama is left on your step with an empty plate. You are out, at any rate.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-llama_follower"]},
            "failure_sets": {"flags": ["-llama_follower"]},
        },
    ],
}
