# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   school_kevin_returns [school/kevin_returns.py]: make_kevin_a_luxury_twig_palace, follow_the_care_sheet_to_the_letter on a win (in 6 to 20 days)
# --- End of story links ---

# The Class Stick Insect

EVENT = {
    "id": "school_class_stick_insect",
    "stages": ["teen"],
    "title": "The Class Stick Insect",
    "description": (
        "Every Friday, one pupil takes the class stick insect home for the weekend. "
        "This week, the name drawn from the hat is yours.\n\n"
        "The stick insect is called Kevin. It is in a jar. It has a care sheet "
        "with eleven rules, and you can't help noticing that Kevin looks "
        "exactly like a twig. Possibly a twig with a mortgage."
    ),
    "options": [
        {
            "label": "Make Kevin a luxury twig palace",
            "description": "A shoebox, some leaves and fairy lights.",
            "critical_success": "Kevin settles in so well that your whole family sits and watches him for an evening, and nobody mentions the telly.",
            "success": "Kevin climbs the best twig and holds it for an hour. Your family is quietly moved.",
            "mild_success": "Kevin seems fine with it. At least, he hasn't moved.",
            "mild_failure": "The fairy lights are too warm and Kevin hides behind the biggest leaf all weekend.",
            "failure": "Kevin escapes the shoebox and you spend Sunday looking at every plant in the house.",
            "critical_failure": "You find Kevin on Monday morning inside your school bag. Mr Hartley says it counts as a separate incident.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Follow the care sheet to the letter",
            "description": "Eleven rules. You will obey all of them.",
            "critical_success": "Kevin is declared the healthiest stick insect in the school's history, and you get a sticker.",
            "success": "Kevin is returned in perfect shape, with a handwritten note from your mother.",
            "mild_success": "You miss rule seven, but Kevin doesn't seem to notice.",
            "mild_failure": "You misread a rule and mist Kevin twice. He looks soggy but resigned.",
            "failure": "Rule nine says 'never touch'. You touched. Kevin has opinions.",
            "critical_failure": "Rule eleven says 'do not name the stick insect'. You renamed him Brian, and everyone is very serious about it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
        {
            "label": "Take Kevin on a day out",
            "description": "He's been in a jar for months. He deserves it.",
            "critical_success": "Kevin rides on your shoulder through the park and a small crowd gathers. You are briefly the most interesting person in town.",
            "success": "A nice day out. Kevin sits on a bench and looks like a twig, with great dignity.",
            "mild_success": "It rains, and you spend most of it in a bus shelter with a very still passenger.",
            "mild_failure": "A pigeon takes an interest in Kevin, and you have to run.",
            "failure": "Kevin goes missing in a hedge. You find a stick that is probably him.",
            "critical_failure": "You come back with a stick. It might be Kevin, or it might be a stick, and nobody dares say.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "fitness": "+XS", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "key": "pass_kevin_to_your_sibling",
            "label": "Pass Kevin to your brother",
            "description": "It's family. He'll cope.",
            "critical_success": "Your little brother and Kevin bond over the weekend, and you are thanked and owed a favour.",
            "success": "Your little brother takes to Kevin, and the jar is returned on time.",
            "mild_success": "Your little brother is faintly nervous, but Kevin gets home in one piece.",
            "mild_failure": "Your little brother puts Kevin on a shelf and forgets, and you find the jar later.",
            "failure": "Your little brother tells your teacher, with total honesty, who looked after Kevin.",
            "critical_failure": "Your little brother lent Kevin to a friend, who lent him to a friend, and the jar has not been seen since Saturday.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
