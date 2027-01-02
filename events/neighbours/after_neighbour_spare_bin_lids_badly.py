# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_spare_bin_lids [neighbours/spare_bin_lids.py]: run_a_street_lid_amnesty on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_spare_bin_lids, when "run_a_street_lid_amnesty" went badly.

EVENT = {
    "id": "after_neighbour_spare_bin_lids_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_spare_bin_lids",
        "option": "run_a_street_lid_amnesty",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Lid Inquiry",
    "description": "Your **lid amnesty** went badly. The neighbours in dressing gowns have formed a group to investigate it, and they want to question you first.",
    "options": [
        {
            "label": "Answer their questions",
            "key": "give_evidence",
            "description": "The whole truth about lids",
            "critical_success": "Your account is so clear that every lid finds its home and you get a standing ovation in slippers.",
            "success": "They accept your version and close the matter.",
            "mild_success": "They accept most of it, except the bit about the car roof.",
            "mild_failure": "You muddle the colours under questioning.",
            "failure": "You contradict yourself and are asked to sit on the step.",
            "critical_failure": "As you swear you have no spare lids, one falls out of your own shed.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Number every lid",
            "description": "Paint and a system",
            "critical_success": "Your scheme is so elegant the council adopts it and sends a little reward.",
            "success": "Painted numbers on every lid. Peace at last.",
            "mild_success": "It works, though number six is claimed twice.",
            "mild_failure": "You paint the wrong numbers on in the rain.",
            "failure": "You paint a lid that turns out to belong to a very valuable old dustbin.",
            "critical_failure": "You spill the paint on a car and pay to have it cleaned.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Say you're busy",
            "key": "plead_a_prior_engagement",
            "description": "Slip out the back",
            "critical_success": "Without you, the inquiry falls apart and everyone quietly forgives everyone.",
            "success": "You miss it completely. It slowly comes to nothing.",
            "mild_success": "They hold your place with a chair and a lid.",
            "mild_failure": "They hold the inquiry under your window.",
            "failure": "They find you crouched behind your own bin.",
            "critical_failure": "Without you there, they decide you are guilty of every lid crime since 1998. Nobody on the street will speak to you.",
            "effects": {"health": "+XS", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
