# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_many_hands [gym_chads/many_hands.py]: any option (in 6 to 20 days)
# --- End of story links ---

# Winston Moves House
# The chads carried your sofa; now it's Big Winston's turn.

EVENT = {
    "id": "gym_chads_winston_moves_house",
    "once": True,
    "faction": "gym_chads",
    "conditions": {"flags": ["item_gym"]},
    "after": [
        {
            "event": "gym_chads_many_hands",
            "option": "let_them_carry_everything",
            "outcome": "any",
            "in_days": [6, 20],
        },
        {
            "event": "gym_chads_many_hands",
            "option": "join_in_and_carry_something_small",
            "outcome": "any",
            "in_days": [6, 20],
        },
        {
            "event": "gym_chads_many_hands",
            "option": "make_them_all_tea",
            "outcome": "any",
            "in_days": [6, 20],
        },
    ],
    "title": "Winston Has a Sofa Too",
    "description": "Big Winston walks up shyly, playing with the bottom of his vest. He's moving. He has one sofa, one armchair and forty-six framed photographs of the gym.\n\n'You don't have to,' he says, already starting to cry. 'Only you did have a sofa once.'",
    "options": [
        {
            "label": "Take one end of the sofa",
            "description": "He'll take the other. Obviously.",
            "critical_success": "You keep up all four flights. Winston declares you family and hangs your photograph on the wall that same night.",
            "success": "A hard, happy day of lifting. He says 'good form' on every stair.",
            "mild_success": "He ends up carrying the sofa, with you on it, saying you helped.",
            "mild_failure": "You drop your end on the second landing and he apologises to you.",
            "failure": "You get wedged in the stairwell until Bernadette frees you with one arm.",
            "critical_failure": "The sofa goes through the banisters. Winston cries, then you do.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"rep": {"gym_chads": "+2"}},
        },
        {
            "label": "Organise the boxes",
            "description": "Somebody needs a marker pen.",
            "critical_success": "Every box is labelled, and Winston finds his toothbrush first time. He calls it the kindest thing anyone has done for him.",
            "success": "A calm, orderly move and flapjacks on the floor after.",
            "mild_success": "Mostly right, apart from the box marked 'kettle' with a kettlebell in.",
            "mild_failure": "You label everything 'misc'.",
            "failure": "The photographs go in the box marked 'bin'. You catch it just in time.",
            "critical_failure": "You send the van to your own house.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"gym_chads": "+1"}},
        },
        {
            "label": "Send flapjacks and apologies",
            "description": "Your back says no.",
            "critical_success": "The flapjacks are so good that the chads move him twice, out of sheer energy.",
            "success": "He understands completely and saves you a photograph.",
            "mild_success": "He says it's fine in a very small voice.",
            "mild_failure": "The flapjacks don't arrive until he has unpacked.",
            "failure": "He reads your note aloud and everyone in the vans has a little cry.",
            "critical_failure": "The flapjacks have nuts. Bernadette again.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "failure_sets": {"rep": {"gym_chads": "-1"}},
        },
    ],
}
