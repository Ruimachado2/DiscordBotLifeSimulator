# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_stray_robe [llama_cult/stray_robe.py]: hang_it_on_the_lamp_post on a loss (in 2 to 8 days)
# May book:
#   then_llama_stray_robe [llama_cult/then_llama_stray_robe.py]: make_it_a_porch_cushion on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_stray_robe, when "hang_it_on_the_lamp_post" went badly.

EVENT = {
    "id": "after_llama_stray_robe",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_stray_robe",
        "option": "hang_it_on_the_lamp_post",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Robe Problem",
    "description": "Hanging that stray robe on the lamp post **did not get rid of the problem**. This morning there is beige cloth at your gate again, and it looks settled.",
    "options": [
        {
            "label": "Wash it and post it",
            "description": "Clean, folded and somebody else's.",
            "critical_success": "It reaches the right owner, who sends back a very generous thank-you.",
            "success": "Off it goes, and it stays gone.",
            "mild_success": "It goes, though they post you a leaflet straight back.",
            "mild_failure": "The parcel comes back marked 'too well wrapped'.",
            "failure": "It shrinks in the wash and you must write a long letter.",
            "critical_failure": "It turns your whole load of washing beige, and some of those clothes were your best.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Call a street meeting",
            "description": "This affects everyone's lamp posts.",
            "critical_success": "The neighbours cheer your leadership and carry the whole lot back to the hall in one solemn march.",
            "success": "A neighbour with a van offers to drop it round. Sorted.",
            "mild_success": "Everyone agrees something should be done, and somebody else does it.",
            "mild_failure": "The meeting is about parking within five minutes.",
            "failure": "You are voted Keeper of the Robe.",
            "critical_failure": "Half the street decides they quite fancy it, and there is a tug of war on your step.",
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Make it a porch cushion",
            "description": "Stuff it and sit on it.",
            "critical_success": "It is the comfiest cushion ever made. You doze on the step and wake up feeling ten years better.",
            "success": "A handsome cushion. No one suspects a thing.",
            "mild_success": "A lumpy cushion, but it's yours.",
            "mild_failure": "Robed people stop to ask if they may bow to the cushion.",
            "failure": "The cushion bursts and you are picking out beige fluff until supper.",
            "critical_failure": "A queue forms to sit on it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
        },
    ],
}
