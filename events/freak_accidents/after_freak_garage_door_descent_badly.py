# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_garage_door_descent [freak_accidents/garage_door_descent.py]: shout_at_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_garage_door_descent, when "shout_at_it" went badly.

EVENT = {
    "id": "after_freak_garage_door_descent_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_garage_door_descent",
        "option": "shout_at_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Doors Have Heard",
    "description": "Shouting at that garage door did you no good at all, and it seems doors talk. Since then the supermarket doors won't open for you, the lift pretends not to see you and **every automatic door in town** has gone cold.",
    "options": [
        {
            "label": "Apologise to a door",
            "description": "Pick one and say sorry properly.",
            "critical_success": "The bank's revolving door forgives you on behalf of them all and gives you a celebratory spin.",
            "success": "The library door sighs open. Word will get round.",
            "mild_success": "It opens halfway, which is a start.",
            "mild_failure": "It waits until you've finished, then stays shut.",
            "failure": "A passer-by films the whole speech.",
            "critical_failure": "The door accepts, then closes on your coat.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Sneak in behind others",
            "description": "Walk very close to strangers.",
            "critical_success": "You master it so well you're never touched again, and make a new friend in a porch.",
            "success": "It works beautifully.",
            "mild_success": "You get some odd looks but you get in.",
            "mild_failure": "The person ahead thinks you're following them.",
            "failure": "The doors spot you and nip your heels.",
            "critical_failure": "You're trapped between two sets for the whole of lunch.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "conduct": "shifty",
        },
        {
            "label": "Only use hinged doors",
            "description": "Stick to the old-fashioned kind.",
            "critical_success": "You find wonderful little shops with bells on the doors, and one gives you a loyalty gift.",
            "success": "A quieter life with proper handles.",
            "mild_success": "It's a longer walk to everything.",
            "mild_failure": "You go without milk for days.",
            "failure": "You walk into one marked 'pull'.",
            "critical_failure": "The hinged doors side with the automatic ones and slam on your fingers.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
