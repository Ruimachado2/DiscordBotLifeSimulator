# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_garage_door_descent [freak_accidents/garage_door_descent.py]: shout_at_it on a win (in 2 to 8 days)
# May book:
#   then_freak_garage_door_descent [freak_accidents/then_freak_garage_door_descent.py]: shout_for_the_whole_street on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_garage_door_descent, when "shout_at_it" went well.

EVENT = {
    "id": "after_freak_garage_door_descent",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_garage_door_descent",
        "option": "shout_at_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Door Whisperer",
    "description": "You **shouted at a garage door and it obeyed**. The neighbours saw. Now there is a polite line of people with stuck gates, blinds and one defiant umbrella.",
    "options": [
        {
            "label": "Shout for the whole street",
            "description": "Use your gift.",
            "critical_success": "Everything opens at once. The street cheers and someone presses a note into your hand.",
            "success": "You shout three gates open and collect a cake.",
            "mild_success": "The blinds obey. The umbrella needs a day to think.",
            "mild_failure": "Your voice cracks and the gate laughs, or creaks.",
            "failure": "Everything you shout at closes tighter.",
            "critical_failure": "The umbrella opens at speed and takes a window with it.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Try asking nicely",
            "description": "A softer method.",
            "critical_success": "One kind word and every hinge in the road swings free. You have found something deep.",
            "success": "Manners work. Who knew?",
            "mild_success": "They respond to 'please', slowly.",
            "mild_failure": "The gate takes you for a pushover.",
            "failure": "You talk to a blind for an hour. It stays down.",
            "critical_failure": "The umbrella becomes attached to you and follows you about, flapping.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Admit it was a fluke",
            "description": "No powers here.",
            "critical_success": "They are charmed by your modesty and fix their own things, then bring you biscuits.",
            "success": "A few sighs and everyone goes home.",
            "mild_success": "They leave, not wholly convinced.",
            "mild_failure": "They think you are keeping the best shout for someone else.",
            "failure": "They leave their stuck things with you.",
            "critical_failure": "The garage door hears you and slams, delighted to be free.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
    ],
}
