# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_robot_rebellion [school/robot_rebellion.py]: sign_the_treaty on a win (in 50 to 110 days)
# May book:
#   school_bike_sheds_demolition [school/bike_sheds_demolition.py]: any option except send_a_polite_card on a win (in 25 to 70 days)
# --- End of story links ---

# The Robot's Embassy
# Follows signing the science fair robot's treaty.

EVENT = {
    "id": "school_robot_embassy",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "school_robot_rebellion",
        "option": "sign_the_treaty",
        "outcome": "win",
        "in_days": [50, 110],
    },
    "title": "An Invitation from the Bike Sheds",
    "description": "A stiff card drops through the door. The Sovereign Nation of the Bike Sheds is celebrating its anniversary and requests the presence of its first ally.\n\nYour old science fair robot has built an embassy. It has a flag. It has bunting made from worksheets.",
    "options": [
        {
            "label": "Attend as guest of honour",
            "description": "Wear something smart.",
            "critical_success": "The robot unveils a statue of you made from bicycle bells. It plays your name when the wind blows.",
            "success": "A lovely reception. The robot says, in front of the whole school council, that you are why it believes in people.",
            "mild_success": "The canapés are washers, but the welcome is warm.",
            "mild_failure": "You stand through an anthem that lasts fifty minutes.",
            "failure": "You sit on the national throne by mistake. It is a serious incident.",
            "critical_failure": "Your speech accidentally declares war on the staff room. It takes all evening to undo.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "critical_success_sets": {"rep": {"appliances": "+2"}},
            "sets": {"rep": {"appliances": "+1"}},
        },
        {
            "label": "Ask for a trade deal",
            "description": "It owes you pocket money.",
            "critical_success": "The robot pays you back with interest, and a crate of confiscated sherbet.",
            "success": "A fair deal is struck: a small sum for first-ally services.",
            "mild_success": "You get paid in bicycle reflectors, which are worth a bit.",
            "mild_failure": "Negotiations stall on the price of oil.",
            "failure": "The robot reads you the small print of the old treaty. You owe it several favours.",
            "critical_failure": "The deal is voided and your name is struck from the flag.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Send a polite card",
            "description": "You're busy. Nations understand.",
            "critical_success": "The card is framed and hung in the embassy above the radiator.",
            "success": "A very formal thank-you arrives, with a sticker.",
            "mild_success": "The robot replies with forty questions about why.",
            "mild_failure": "Your card is held at the border for checks.",
            "failure": "The robot takes it as a diplomatic snub and photocopies its disappointment.",
            "critical_failure": "Every appliance in your house hears about it by teatime.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
            "critical_failure_sets": {"rep": {"appliances": "-2"}},
        },
    ],
}
