# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_society_invitation [society/after_society_invitation.py]: wash_it_and_put_it_on_the_step on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_society_invitation, when "wash_it_and_put_it_on_the_step" went well.

EVENT = {
    "id": "then_society_invitation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_society_invitation",
        "option": "wash_it_and_put_it_on_the_step",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Rest of the Cutlery",
    "description": "**The little spoon you washed was collected** from your step. It seems you've done too good a job: this morning there's a velvet roll on the mat holding thirty more, all dull, and a card saying 'If convenient'.",
    "options": [
        {
            "label": "Polish the lot",
            "description": "Get ready to rub hard.",
            "critical_success": "They shine like little moons. A hamper appears on the step with an envelope of crisp notes tucked inside.",
            "success": "Collected by noon, with a card saying 'Adequate', which you gather is high praise.",
            "mild_success": "Twenty-nine pass. One comes back for another go.",
            "mild_failure": "You use the wrong cloth and hear a distant tut.",
            "failure": "The polish gets everywhere except the spoons.",
            "critical_failure": "You drop the roll down the front steps and the whole street hears thirty spoons and one very big tut.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask what it's for",
            "description": "Leave a note tied to the roll.",
            "critical_success": "The reply is a single word nobody has seen written down before. You feel cleverer for having read it.",
            "success": "The reply says 'Spoons'. Well, that makes sense.",
            "mild_success": "The reply says 'You'll see', and you don't, but it's polite.",
            "mild_failure": "The reply is a tut, neatly typed.",
            "failure": "Your note comes back with the spelling corrected.",
            "critical_failure": "The roll is withdrawn and your own spoons go with it for a week.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave them as they are",
            "description": "You don't work for them.",
            "critical_success": "A card arrives: 'Quite right.' Apparently it was a test, and you get a fine silver teaspoon to keep.",
            "success": "They're gone by evening. No tut.",
            "mild_success": "They're gone by evening, with one faint sigh.",
            "mild_failure": "They sit there for three days, looking dull and unhappy with you.",
            "failure": "It rains, and they're duller, and it's noticed.",
            "critical_failure": "You're tutted at by a stranger, a postbox and, you're fairly sure, a gate.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
