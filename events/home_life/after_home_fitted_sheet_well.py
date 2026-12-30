# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_fitted_sheet [home_life/fitted_sheet.py]: roll_it_up_and_shove_it_away on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_fitted_sheet, when "roll_it_up_and_shove_it_away" went well.

EVENT = {
    "id": "after_home_fitted_sheet_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_fitted_sheet",
        "option": "roll_it_up_and_shove_it_away",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Ball Unrolls",
    "description": "You **shoved the fitted sheet away** as a ball and shut the door on it. Today you need clean bedding, and the ball is waiting, somewhat rounder than you remember.",
    "options": [
        {
            "label": "Put it straight on",
            "description": "Creases are a state of mind",
            "critical_success": "It snaps onto all four corners in one go. You stand back, moved, and sleep like a lord.",
            "success": "It goes on with only a brief wrestle. The creases vanish by bedtime.",
            "mild_success": "Three corners go on. The fourth holds until about two in the morning.",
            "mild_failure": "It goes on sideways, so one end of the mattress is bare. You sleep diagonally.",
            "failure": "The corners ping off one by one all night. You wake up wrapped like a parcel.",
            "critical_failure": "The elastic fires it across the room and takes a lamp with it.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Iron it flat first",
            "description": "Show it who is in charge",
            "critical_success": "You iron it so flat it looks bought. A visitor asks to be taught, and you accept the role humbly.",
            "success": "It comes out smooth and smelling of warm cotton. A small, total victory.",
            "mild_success": "The middle is perfect. The corners remain a rumour.",
            "mild_failure": "You iron a crease in so sharp that it can be felt through pyjamas.",
            "failure": "The elastic sticks to the iron and you spend the evening scraping.",
            "critical_failure": "You iron the same spot while reading a message and leave a brown triangle the size of your head.",
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Start a cupboard system",
            "description": "Roll everything else to match",
            "critical_success": "Every item is now a neat ball, sorted by colour. You open the door just to look.",
            "success": "The whole cupboard goes over to balls and, against all sense, it works.",
            "mild_success": "It works for towels. Pillowcases refuse to take part.",
            "mild_failure": "One ball goes in too many and the rest come out to discuss it.",
            "failure": "You open the door and are bowled over by a slow landslide of linen.",
            "critical_failure": "You force the door until the shelf gives way, and everything comes down, shelf included.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
