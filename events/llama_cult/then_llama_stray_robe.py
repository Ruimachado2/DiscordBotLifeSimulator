# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_stray_robe [llama_cult/after_llama_stray_robe.py]: make_it_a_porch_cushion on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_stray_robe, when "make_it_a_porch_cushion" went well.

EVENT = {
    "id": "then_llama_stray_robe",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_stray_robe",
        "option": "make_it_a_porch_cushion",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Cushion's Admirers",
    "description": "You turned the stray robe into a porch cushion, and it sits there looking pleased. This morning **someone has come to claim it**, stuffing and all.",
    "options": [
        {
            "label": "Give it back",
            "description": "It was theirs first",
            "critical_success": "They are so touched by your kindness that they sew you a brand new cushion with a pocket, and there's money in the pocket.",
            "success": "They thank you warmly and you feel light.",
            "mild_success": "They take it, and look hurt about the stuffing.",
            "mild_failure": "They want you to take the stitches out first.",
            "failure": "You tug the last stitch and it bursts all over them.",
            "critical_failure": "They say it was never a cushion kind of robe, and want a new one bought.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let them sit on it",
            "description": "Share and share alike",
            "critical_success": "You sit side by side on the step for hours, and it's the most restful morning of your life.",
            "success": "A shared cushion and a shared pot of tea.",
            "mild_success": "It's a tight squeeze.",
            "mild_failure": "They won't get up.",
            "failure": "They take your half.",
            "critical_failure": "They invite the flock to take turns, and your step is booked till spring.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say it's a different robe",
            "description": "Many things are beige",
            "critical_success": "They examine it, apologise most humbly and leave a tin of flapjacks for the bother.",
            "success": "They believe you and wander off.",
            "mild_success": "They believe you, but look back twice.",
            "mild_failure": "They check the label.",
            "failure": "Their name is sewn inside in large letters.",
            "critical_failure": "They show the whole street the name label, and the street tuts.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
