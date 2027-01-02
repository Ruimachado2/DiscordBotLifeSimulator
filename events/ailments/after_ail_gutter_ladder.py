# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_gutter_ladder [ailments/gutter_ladder.py]: go_up_the_ladder on a win (in 2 to 8 days)
# May book:
#   then_ail_gutter_ladder [ailments/then_ail_gutter_ladder.py]: up_you_go_again on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ail_gutter_ladder, when "go_up_the_ladder" went well.

EVENT = {
    "id": "after_ail_gutter_ladder",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_gutter_ladder",
        "option": "go_up_the_ladder",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Ladder Person",
    "description": "You **went up that ladder held together with string and cleared the gutter**, and someone saw. Now a neighbour is at the door asking if you could just climb up and fetch a slipper off their porch roof.",
    "options": [
        {
            "label": "Up you go again",
            "description": "The ladder and you are old friends",
            "critical_success": "You fetch the slipper, its partner and a kite missing since spring. The street applauds.",
            "success": "Up and down with the slipper. The neighbour makes you take a tin of biscuits.",
            "mild_success": "You get the slipper down, mostly by knocking it off with your elbow.",
            "mild_failure": "The string creaks and you come down without the slipper.",
            "failure": "A step breaks and you land in a barrel of rainwater.",
            "critical_failure": "The ladder folds up entirely with you halfway, and the slipper stays put.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -20},
            "checks": {"fitness": 1},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Invent a slipper grabber",
            "description": "A broom, a fork and much tape",
            "critical_success": "Your grabber is a triumph. People borrow it for weeks.",
            "success": "The fork hooks the slipper first time.",
            "mild_success": "It works on the fourth go, and the tape mostly holds.",
            "mild_failure": "The fork falls off and now that's on the roof too.",
            "failure": "The whole contraption ends up beside the slipper.",
            "critical_failure": "The broom head swings round and clonks you on the nose.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "checks": {"intelligence": 1},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Say you've hung up your ladder",
            "description": "One gutter was enough",
            "critical_success": "They agree you've done your bit and ask you to tea instead. It's excellent tea.",
            "success": "They understand, and fetch it themselves with a rake.",
            "mild_success": "They go away a bit disappointed, but cheerful enough.",
            "mild_failure": "They stand under the porch looking sad at you until it gets awkward.",
            "failure": "They try it themselves and you end up holding the ladder for an hour.",
            "critical_failure": "The slipper falls on your head as you're explaining why you can't.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
