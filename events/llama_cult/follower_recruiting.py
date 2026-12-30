# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_follower_recruiting [llama_cult/after_llama_follower_recruiting.py]: post_them_all_in_the_recycling on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A follower's turn with the leaflets.

EVENT = {
    "id": "llama_follower_recruiting",
    "title": "Leaflet Duty",
    "description": "You've been handed two hundred leaflets and a tray of flapjacks. 'Bring us someone new,' says the robe in charge. 'Not too impressive. We can't cope with impressive.'",
    "faction": "cult",
    "conditions": {"flags": ["llama_follower"]},
    "options": [
        {
            "label": "Knock on doors",
            "description": "Smile first, knock second.",
            "critical_success": "You come back with an entire household, all pleasantly unremarkable. You're the talk of the hall.",
            "success": "One nice person says they'll pop along.",
            "mild_success": "Someone takes a leaflet to prop up a table.",
            "mild_failure": "Every door closes. Gently, but every one.",
            "failure": "You knock at a house where they're already furious with the cult.",
            "critical_failure": "You're chased down the street by a woman with a mop.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Just give out the flapjacks",
            "description": "Let the baking do the talking.",
            "critical_success": "A crowd forms and half of it asks where the hall is.",
            "success": "Happy faces, empty tray.",
            "mild_success": "The flapjacks go. The leaflets don't.",
            "mild_failure": "You eat most of them yourself.",
            "failure": "A dog gets the lot.",
            "critical_failure": "One person loses a filling and you're held responsible.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Post them all in the recycling",
            "description": "And report a marvellous afternoon.",
            "critical_success": "They say the fewer who come, the humbler it is, and give you a medal made of card.",
            "success": "Nobody checks. You've had a lovely free afternoon.",
            "mild_success": "They believe you, mostly.",
            "mild_failure": "A robe was standing by the bin.",
            "failure": "The recycling is collected by a member of the flock.",
            "critical_failure": "The leaflets blow out all over town with your name on the back.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "shifty",
        },
        {
            "label": "Admit your heart isn't in it, and leave",
            "description": "Hand back the tray.",
            "critical_success": "They admire your honesty so much that they let you keep the flapjacks. You're no longer a follower.",
            "success": "They thank you for telling them. You've left the flock.",
            "mild_success": "They ask if you're sure four times. You are, and you're out.",
            "mild_failure": "They give you a leaflet on your way out, from habit. But out you are.",
            "failure": "There are tears on the flapjacks. You've left, and feel a heel.",
            "critical_failure": "Your phone says 'llama traitor' for a week. You're still free.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-llama_follower"]},
            "failure_sets": {"flags": ["-llama_follower"]},
            "conduct": "honest",
        },
    ],
}
