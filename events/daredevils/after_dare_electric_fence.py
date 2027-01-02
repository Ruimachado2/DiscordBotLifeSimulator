# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_electric_fence [daredevils/electric_fence.py]: pick_truth_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_electric_fence, when "pick_truth_instead" went badly.

EVENT = {
    "id": "after_dare_electric_fence",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_electric_fence",
        "option": "pick_truth_instead",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Truth Gets Around",
    "description": "Picking truth instead of the electric fence backfired badly. Your confession has been travelling round town ever since, and it now **involves a horse**.",
    "options": [
        {
            "label": "Set the record straight",
            "description": "Tell people what you really said.",
            "critical_success": "You tell it so well that nobody tells the horse version ever again, and people admire how brave you are.",
            "success": "Most people accept the horseless version.",
            "mild_success": "You get rid of the horse, but it's now a donkey.",
            "mild_failure": "Correcting it just spreads it further.",
            "failure": "A second horse appears in the story.",
            "critical_failure": "The farmer wants to know what you did to his horse.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Apologise to the cow",
            "description": "Somebody was upset. Start somewhere.",
            "critical_success": "The cow accepts, the party people hear of it and everyone agrees you're all right really.",
            "success": "A quiet word over the gate. You both feel better.",
            "mild_success": "The cow chews and looks elsewhere.",
            "mild_failure": "You apologise to the wrong cow.",
            "failure": "You lean on the fence to do it. Very electric.",
            "critical_failure": "The whole herd wants one, individually.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": -15},
            "conduct": "kind",
        },
        {
            "label": "Make the story bigger",
            "description": "If you can't stop it, enjoy it.",
            "critical_success": "Your version has a horse, a balloon and a marching band, and you're booked to tell it for money.",
            "success": "You're now a legend with a horse. There are worse things.",
            "mild_success": "People enjoy it and believe about a third.",
            "mild_failure": "Somebody has photographs proving there was no horse.",
            "failure": "Your old teacher hears the horse version.",
            "critical_failure": "Somebody gives you a horse's feed bill.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
