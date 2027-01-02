# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_room_sold [family_chaos/room_sold.py]: negotiate_with_maurice on high success (in 5 to 14 days)
# --- End of story links ---

# Follows the magician renting the shed (family_room_sold).

EVENT = {
    "id": "family_maurice_in_the_shed",
    "stages": ["teen"],
    "once": True,
    "title": "The Tenant in the Shed",
    "description": "Maurice the magician has settled into the shed. He has put up a brass nameplate and a small chimney. Tonight he has a proper audition for a cruise line, and his assistants have flown away. They were all doves.",
    "after": {
        "event": "family_room_sold",
        "option": "negotiate_with_maurice",
        "outcome": "success",
        "in_days": [5, 14],
    },
    "options": [
        {
            "label": "Be his assistant",
            "description": "Stand still and look amazed.",
            "critical_success": "Maurice gets the job and, before he sails, makes your brother's homework vanish and yours appear, finished.",
            "success": "You're sawn, spun and put back. Maurice gets the job and pays you in real money.",
            "mild_success": "It goes well enough. You are still a bit sideways at teatime.",
            "mild_failure": "You reveal the trick by sneezing in the box.",
            "failure": "You vanish as planned and reappear at the neighbours', during their tea.",
            "critical_failure": "Maurice vanishes and you don't. He turns up in your wardrobe, asking about the room.",
            "effects": {"money": "+S", "happiness": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Round up the doves",
            "description": "They know the way to the bird table.",
            "critical_success": "The doves line up on your arm like old friends. Maurice says it took him nine years to do that.",
            "success": "You tempt them back with toast. Maurice is so grateful that he cries.",
            "mild_success": "You catch most. One has chosen a new life.",
            "mild_failure": "The doves look down at you from the roof and feel sorry for you.",
            "failure": "They move into your bedroom, which is where they wanted to be all along.",
            "critical_failure": "One of them was a pigeon in make-up. It is furious at being found out.",
            "effects": {"happiness": "+S", "fitness": "+S"},
            "checks": {"fitness": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Stay indoors and leave him to it",
            "conduct": "selfish",
            "description": "Magicians are grown-ups, mostly.",
            "critical_success": "He does it alone with a sock puppet for a dove and the cruise line has never seen anything braver.",
            "success": "He just about manages. Later he leaves a bag of chocolate coins on your step. Some are real.",
            "mild_success": "He gets a part-time offer: Sundays, on a smaller boat.",
            "mild_failure": "He plays sad music through the shed wall all evening.",
            "failure": "He fails the audition and will be in the shed for ever.",
            "critical_failure": "He practises the big finish without help. The shed is now in two halves, and so is your dad's bike.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
