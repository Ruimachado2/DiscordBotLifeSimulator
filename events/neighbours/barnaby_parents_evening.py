# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_too_friendly [neighbours/too_friendly.py]: confront_him_directly, investigate_at_night on a win (in 5 to 14 days)
# --- End of story links ---

# Follows finding out what is under Barnaby's coat.

EVENT = {
    "id": "neighbour_barnaby_parents_evening",
    "once": True,
    "title": "Barnaby Has a Parents' Evening",
    "after": [
        {
            "event": "neighbour_too_friendly",
            "option": "confront_him_directly",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "neighbour_too_friendly",
            "option": "investigate_at_night",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "description": "Barnaby is on your step, coat buttoned wrong. The top third of him whispers that the school has asked to meet a grown-up, and the only grown-up any of them knows who knows about the coat is you. There is a casserole in it.",
    "options": [
        {
            "label": "Go along as their grown-up",
            "description": "Wear something sensible.",
            "critical_success": "All three get glowing reports. On the way home they introduce you to a passer-by as 'ours', and you have to look at the sky for a bit.",
            "success": "You nod wisely through fractions and volcanoes. Everyone passes, including you.",
            "mild_success": "It goes fine, apart from the bit where you get all three names wrong.",
            "mild_failure": "The teacher asks your relationship to the child and you say 'neighbour-ish'.",
            "failure": "One of them has been selling casseroles in the playground. You're asked to stay behind.",
            "critical_failure": "The teacher turns out to be two children in a cardigan. Nobody knows what to do.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"flags": ["barnaby_friends"]},
        },
        {
            "label": "Be the bottom of the coat",
            "description": "Somebody has to hold them up.",
            "critical_success": "Four of you make the tallest, most convincing adult in the county. The school asks Barnaby to be a governor.",
            "success": "A flawless evening, seen entirely through a buttonhole.",
            "mild_success": "You make it through, though Barnaby now walks with your limp.",
            "mild_failure": "Your knees go during the maths report.",
            "failure": "You sneeze. Barnaby sneezes from three places at once.",
            "critical_failure": "The coat comes apart in the school hall in front of the whole PTA.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say they need a real grown-up",
            "description": "Gently.",
            "critical_success": "Their nan, it turns out, is two streets away and overjoyed. She sends you a trifle every Sunday for the trouble.",
            "success": "You help them ring an aunt. It all gets sorted, kindly.",
            "mild_success": "They say they'll think about it, and wear a bigger hat in the meantime.",
            "mild_failure": "Three lower lips wobble at three different heights.",
            "failure": "Barnaby thinks you've stopped liking him. The casserole goes home again.",
            "critical_failure": "They ask the postman, who tells everyone.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
        },
    ],
}
