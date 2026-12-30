# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_follower_minding [llama_cult/after_llama_follower_minding.py]: read_him_the_list on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Minding Bartholomew for an afternoon.

EVENT = {
    "id": "llama_follower_minding",
    "title": "Bartholomew Needs Minding",
    "description": "The elders are off to buy more beige. Somebody has to mind Bartholomew for the afternoon. They give you his rope, a bag of carrots and a list headed 'Things He Is Not To Find Out'.",
    "faction": "cult",
    "conditions": {"flags": ["llama_follower"]},
    "options": [
        {
            "label": "Take him for a gentle walk",
            "description": "Stick to quiet streets.",
            "critical_success": "He behaves like an angel and people stop to tell you so.",
            "success": "A pleasant stroll and home in one piece.",
            "mild_success": "He drags you through one flower bed.",
            "mild_failure": "He stops at a bus shelter and won't be moved until evening.",
            "failure": "He sees his reflection and takes offence at you.",
            "critical_failure": "He slips the rope and attends a wedding.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Read him the list",
            "description": "Honesty is the best policy, even with llamas.",
            "critical_success": "He listens gravely, forgives everyone on it and hums you to sleep.",
            "success": "He takes it rather well.",
            "mild_success": "He takes most of it well.",
            "mild_failure": "He didn't know about the second carrot shop. He does now.",
            "failure": "He sulks with his back to you.",
            "critical_failure": "He eats the list, then you're asked where it went.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Feed him carrots until they're back",
            "description": "A quiet llama is a full llama.",
            "critical_success": "He dozes off happily and you get the most restful afternoon of your year.",
            "success": "Peace and crunching.",
            "mild_success": "Peace, until the bag runs out.",
            "mild_failure": "He wants carrots you haven't got.",
            "failure": "He is magnificently unwell.",
            "critical_failure": "He grows so round he can't get through the hall door.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Tie up the rope and resign",
            "description": "Wait for the elders, then leave the flock for good.",
            "critical_success": "They're touched that you waited, and see you off with a carrot cake. You're no longer a follower.",
            "success": "You hand over the rope and part kindly. You've left the flock.",
            "mild_success": "Bartholomew ignores your goodbye. You've still left.",
            "mild_failure": "The elders take so long to come back that you resign by note.",
            "failure": "They think you're upset about the llama and write to you often, but you're out.",
            "critical_failure": "Bartholomew spits on you in farewell. It's official: you've left.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-llama_follower"]},
            "failure_sets": {"flags": ["-llama_follower"]},
        },
    ],
}
