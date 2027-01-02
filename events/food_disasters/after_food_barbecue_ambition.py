# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_barbecue_ambition [food_disasters/barbecue_ambition.py]: enrol_it_in_astronaut_school on a win (in 2 to 8 days)
# May book:
#   then_food_barbecue_ambition [food_disasters/then_food_barbecue_ambition.py]: send_it_a_care_parcel on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_barbecue_ambition, when "enrol_it_in_astronaut_school" went well.

EVENT = {
    "id": "after_food_barbecue_ambition",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_barbecue_ambition",
        "option": "enrol_it_in_astronaut_school",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "A Letter From the Space Agency",
    "description": "Your **barbecue took up the space life**. A letter has arrived on space agency paper. It is homesick, it is struggling with the food and it would like you to do something.",
    "options": [
        {
            "label": "Send it a care parcel",
            "description": "Sausages and love.",
            "critical_success": "Your parcel cheers the whole training base. The barbecue sends back a mission patch with your name on it.",
            "success": "It writes a warm, smoky thank-you. It is staying the course.",
            "mild_success": "The parcel arrives a bit squashed. It is the thought.",
            "mild_failure": "Sausages are not allowed. There is a form.",
            "failure": "The parcel goes to the wrong base and the barbecue keeps complaining about it for ever.",
            "critical_failure": "The sausages levitate out of the box in the sorting office and you get the bill.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Visit on open day",
            "description": "Go and see.",
            "critical_success": "You get a go in the simulator and your barbecue introduces you as its oldest friend.",
            "success": "A wonderful day of rockets and proud barbecue.",
            "mild_success": "You see it briefly, waving a tong across a fence.",
            "mild_failure": "You miss it: it is in a class on weightless onions.",
            "failure": "You press a button you should not have, and it is a loud one.",
            "critical_failure": "Your barbecue is mortified by you and pretends to be somebody else's.",
            "effects": {"happiness": "+M", "intelligence": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Tell it to toughen up",
            "description": "Dreams are hard.",
            "critical_success": "It takes your words to heart, comes top of the next test and credits you on the radio.",
            "success": "It sniffs, stiffens its grill and carries on.",
            "mild_success": "It carries on, but writes shorter letters.",
            "mild_failure": "It sends three more pages about how you never understood it.",
            "failure": "It quits for a day and leaves you to talk to a man from the agency.",
            "critical_failure": "It flares up in the canteen, quoting you, and the agency writes to complain.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
