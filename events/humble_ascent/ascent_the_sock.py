# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_sister_ottoline [humble_ascent/ascent_sister_ottoline.py]: any option (in 1 to 2 days)
# Always books:
#   ascent_the_great_disagreement [humble_ascent/ascent_the_great_disagreement.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part five: why the bell has never sounded right.

EVENT = {
    "id": "ascent_the_sock",
    "title": "The Sock",
    "description": "You're sent to dust the little bell. As far as anybody will admit, it has never been rung properly.\n\nYou look inside. There is a sock in it: beige, carefully folded, with an elder's name label sewn in. Footsteps are coming along the passage.",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "ascent_sister_ottoline", "in_days": [1, 2]}],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Put it back and say nothing",
            "description": "You saw no sock.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["ascent_secret"]},
            "failure_sets": {"flags": ["ascent_blabbed"]},
            "critical_success": "You fold it back exactly as it was, heel to the left. Not a soul could tell.",
            "success": "The sock goes back. You're dusting innocently when the door opens.",
            "mild_success": "It goes back slightly crooked, but nobody looks.",
            "mild_failure": "You're still holding the toe end when the door opens. The news is out by teatime.",
            "failure": "You put it in your pocket by mistake, and pull it out at supper to blow your nose.",
            "critical_failure": "You drop the bell. The sock rolls out to the feet of the whole congregation.",
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Ask the elder about it, privately",
            "description": "There's a name label, after all.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["ascent_secret"]},
            "failure_sets": {"flags": ["ascent_blabbed"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_ally"]},
                    "success": "Sister Ottoline stands guard at the door, silently. The elder confesses over a cup of hot water: a proper ring might be answered, and what then?",
                }
            ],
            "critical_success": "The elder cries, confesses and asks you to be the one who knows. It's the most anyone has trusted you in this hall.",
            "success": "Over a cup of hot water the elder explains: a proper ring might be answered, and what then? You agree to keep it quiet.",
            "mild_success": "The elder says 'what sock?' and then 'don't tell'. You don't.",
            "mild_failure": "The elder is rather deaf. You have to repeat 'SOCK' until heads come round the door.",
            "failure": "The elder denies everything, loudly, and the flock gathers to hear what's denied.",
            "critical_failure": "The elder thinks you're accusing someone of poor laundry and calls a meeting.",
        },
        {
            "label": "Pull it out and hold it up",
            "description": "People should know.",
            "conduct": "honest",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M"},
            "choice_sets": {"flags": ["ascent_blabbed"]},
            "critical_success": "You hold it up high in a ray of light. It's the greatest moment the hall has ever had, and somebody draws a copy of it.",
            "success": "Gasps. The sock is out, and so is the truth. Several people are glad you did it.",
            "mild_success": "Only two people see, but they're the two who tell everyone.",
            "mild_failure": "You're asked why you're waving an elder's sock about.",
            "failure": "The flock decides you brought it with you.",
            "critical_failure": "It flies out of your hand and lands in the elders' soup.",
        },
        {
            "label": "Examine it as Keeper of the Bell",
            "description": "It's your bell. It's your business.",
            "conditions": {"flags": ["path_llama_top"]},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["ascent_secret"]},
            "failure_sets": {"flags": ["ascent_blabbed"]},
            "critical_success": "You know every dent in that bell. You work out that the sock went in after you were named, and by whom. The elder is deeply grateful for your silence.",
            "success": "That wasn't there when you were made Keeper. You have a quiet word, and it stays a quiet word.",
            "mild_success": "You tuck it back until you've thought. A Keeper may think for a very long time.",
            "mild_failure": "You mutter 'who's been in my bell?' rather louder than you meant.",
            "failure": "You take it round asking whose it is, as Keeper. Now everyone knows.",
            "critical_failure": "You declare a Keeper's Emergency. The whole flock arrives in its slippers to look at a sock.",
        },
    ],
}
