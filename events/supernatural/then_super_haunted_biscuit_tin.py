# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_haunted_biscuit_tin [supernatural/after_super_haunted_biscuit_tin.py]: look_under_the_stairs on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_haunted_biscuit_tin, when "look_under_the_stairs" went badly.

EVENT = {
    "id": "then_super_haunted_biscuit_tin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_haunted_biscuit_tin",
        "option": "look_under_the_stairs",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Tin Feels Dreadful",
    "description": "**Looking under the stairs on the biscuit tin's say-so went badly**, and it knows. It has been rattling miserably all morning and would very much like to make it up to you.",
    "options": [
        {
            "label": "Let it make amends",
            "description": "One more tip",
            "critical_success": "'Back of the winter coat,' it says. There's a forgotten roll of notes, and it cheers right up.",
            "success": "It leads you to your missing keys. Now it has made up for it.",
            "mild_success": "It finds you a biscuit. Just the one, but a good one.",
            "mild_failure": "It sends you after something you threw out last spring.",
            "failure": "Its tip is to check under the stairs.",
            "critical_failure": "It's so keen to help that it shrieks tips through the night.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Tell it it's forgiven",
            "description": "Tins have feelings",
            "critical_success": "It clinks with joy and fills itself with shortbread that was never bought by anyone.",
            "success": "It calms down. You both feel better.",
            "mild_success": "It believes you, mostly.",
            "mild_failure": "It wants to hear it again.",
            "failure": "It's so overcome that the lid sticks shut.",
            "critical_failure": "It weeps crumbs all over the kitchen.",
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Move it to a high shelf",
            "description": "No more tips",
            "critical_success": "From up there it whispers only compliments, and you stand a little taller for days.",
            "success": "A quiet kitchen at last.",
            "mild_success": "It's quiet, apart from the odd sulky ping.",
            "mild_failure": "It can see more from up there and comments.",
            "failure": "You drop it on your toe getting it up.",
            "critical_failure": "The shelf comes down, taking the tin, the jam and your good plate.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
