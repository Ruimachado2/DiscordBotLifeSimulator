# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_allotment_list [bureaucracy/council_allotment_list.py]: give_your_place_to_number_one on a loss (in 2 to 8 days)
# May book:
#   then_council_allotment_list [bureaucracy/then_council_allotment_list.py]: make_it_right_with_cake on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_allotment_list, when "give_your_place_to_number_one" went badly.

EVENT = {
    "id": "after_council_allotment_list",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_allotment_list",
        "option": "give_your_place_to_number_one",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Number One Would Like a Word",
    "description": "Your offer to **give your place to the man at number one** went badly wrong. He is now on your step with a folding chair, and says you have upset the queue.",
    "options": [
        {
            "label": "Make it right with cake",
            "description": "Sit him down",
            "critical_success": "Over the third slice he forgives everything and teaches you the ancient art of waiting. It's deeply restful.",
            "success": "He softens, eats two slices and leaves content.",
            "mild_success": "He takes the cake, and keeps a little grievance for later.",
            "mild_failure": "It's the wrong cake. He has waited long enough to be fussy.",
            "failure": "He waits for the cake to cool for five hours, on your sofa.",
            "critical_failure": "He chokes on a cherry and blames the whole system, and you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Take him to sort it out",
            "description": "To the town hall, together",
            "critical_success": "The clerk finds you both a plot, side by side. He is delighted to wait for the beans.",
            "success": "It's straightened out and you're each back where you should be.",
            "mild_success": "It's mostly fixed, after a long sit.",
            "mild_failure": "The queue for the queue office is closed.",
            "failure": "The form moves him to number three.",
            "critical_failure": "He makes a scene with a trowel and you're both asked to leave.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"success": {"council": "+1"}, "critical_failure": {"council": "-1"}},
        },
        {
            "label": "Wait beside him",
            "description": "See what he sees in it",
            "critical_success": "By dusk you understand waiting completely. He calls you his equal and you both go home happy.",
            "success": "A peaceful afternoon on the step, and no more complaints.",
            "mild_success": "He stays till tea and seems calmer.",
            "mild_failure": "You wait badly, and fidget, and he tuts.",
            "failure": "It rains and he will not move.",
            "critical_failure": "You catch a chill and he says it serves the queue right.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
        },
    ],
}
