# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_wedding_confetti_sweeper [weird_jobs/wedding_confetti_sweeper.py]: collect_it_for_craft_use (in 3 to 7 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "job_ring_in_confetti",
    "after": {
        "event": "job_wedding_confetti_sweeper",
        "option": "collect_it_for_craft_use",
        "outcome": "any",
        "in_days": [3, 7],
    },
    "title": "It Was in the Confetti",
    "description": "The wedding venue's on the phone, and it's whispering. The bride's **ring** is missing. They've looked in the cake, the church's water bowl and the swan, and there's only one place left. 'You had the confetti,' it says. 'All of it. In a bag.'\n\nYou look around. There is confetti in everything you own.",
    "options": [
        {
            "label": "Go through every last piece",
            "description": "On your knees, with a teaspoon.",
            "conduct": "kind",
            "critical_success": "It takes nine hours. It's in the sugar bowl. The bride drives over in her dress and holds on to you for a very long time, and there's a reward, and a slice of the cake.",
            "success": "You find it in the fold at the bottom of your trousers. It's back on her finger by dinner.",
            "mild_success": "You find a ring. It's the wrong ring, but there turns out to be someone who's been missing that one since June.",
            "mild_failure": "You find a button, a tooth and a very small horseshoe.",
            "failure": "You sneeze. The first five hours of work are wasted.",
            "critical_failure": "You find it by hoovering. You hear it go up the hoover. It goes round and round, and then there's a noise.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20, "health": -15},
        },
        {
            "label": "Say you'll need the swan",
            "description": "Nobody has really checked the swan.",
            "critical_success": "You sit with the swan until dawn. Around four it looks you in the eye, sighs and gives the ring back. You never tell anyone how.",
            "success": "The swan's brought over in a taxi. It was the swan. It had been the swan the whole time.",
            "mild_success": "It isn't the swan, but it knows something. It keeps looking at the best man.",
            "mild_failure": "The swan won't answer questions without another swan there.",
            "failure": "You accuse the swan. The swan's family arrive.",
            "critical_failure": "You reach inside the swan. You'd only meant to have a look.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
        {
            "label": "Say you threw it all away",
            "description": "It's almost true. You are about to.",
            "conduct": "shifty",
            "critical_success": "They believe you. The next day the ring's on the bride's other hand. It had been there all along. She sends everybody flowers, even you.",
            "success": "They let it go. You sweep the rest out, and don't look too closely at anything shiny.",
            "mild_success": "They thank you. You feel it, under your heel, for the rest of the day, and it turns out to be a crisp.",
            "mild_failure": "They ask where you threw it. You hadn't got that far.",
            "failure": "You find it that night, in your tea. You have to post it back in an envelope with no name on it, wearing gloves.",
            "critical_failure": "The bride comes round to look in your bin. She's still got the dress on. You're standing behind her with a dustpan that sparkles.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-M"},
        },
    ],
}
