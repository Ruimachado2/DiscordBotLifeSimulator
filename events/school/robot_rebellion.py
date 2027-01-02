# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_science_fair [school/science_fair.py]: build_a_robot on a win (in 3 days)
# May book:
#   school_robot_embassy [school/robot_embassy.py]: sign_the_treaty on a win (in 50 to 110 days)
# --- End of story links ---

# The Robot Wants Rights

EVENT = {
    "id": "school_robot_rebellion",
    "stages": ["teen"],
    "followup_only": True,
    "title": "The Robot Wants Rights",
    "description": (
        "Your science fair robot has been busy. It has read every book in "
        "the school library, learned to use the photocopier and declared "
        "itself a sovereign nation in the bike sheds.\n\n"
        "It wants a flag, an anthem and a seat at the school council. It also "
        "wants you, its creator, to sign something."
    ),
    "options": [
        {
            "label": "Sign the treaty",
            "description": "It's polite to recognise new countries.",
            "critical_success": "The bike sheds become a peaceful, well-organised state. The robot names its capital after you and sends a fruit basket.",
            "success": "The robot is satisfied and keeps the bike sheds tidier than they've ever been.",
            "mild_success": "Treaty signed. You now need a passport to collect your bike.",
            "mild_failure": "The small print makes you its official tea-maker. Forever.",
            "failure": "The treaty was a contract for your pocket money. All of it.",
            "critical_failure": "You've signed away the school. The robot is now head teacher. Detentions are given by laser pointer.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Switch it off",
            "description": "There's a big red button on its back. Probably.",
            "critical_success": "You find the button. The robot powers down with a peaceful sigh, then wakes up as a helpful hoover. Everybody wins.",
            "success": "Click. Silence. It was a good robot, really.",
            "mild_success": "It switches off, but plays a sad song first. You'll hear it in your dreams.",
            "mild_failure": "The button was the robot's nose. It is deeply offended.",
            "failure": "The robot dodges, then chases you around the playground with a drill.",
            "critical_failure": "The robot sees you coming and goes very, very fast in your direction with a lot of blades.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "intelligence": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Unplugged by their own science fair robot",
        },
        {
            "label": "Teach it about feelings",
            "description": "Sit down together and watch some sad films.",
            "critical_success": "The robot learns to love, apologises to the bike sheds and becomes the school's kindest counsellor.",
            "success": "It cries oil at the end of the film. It's softer now. It hugs a bit too hard, though.",
            "mild_success": "It understands sadness but not happiness. It's a very gloomy nation now.",
            "mild_failure": "It decides feelings are a waste of time and deletes yours from its memory.",
            "failure": "It learns anger first and practises on the vending machine.",
            "critical_failure": "It learns jealousy. It wants your life. It starts wearing your jumper.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Run away",
            "description": "Leave it to the grown-ups.",
            "critical_success": "The grown-ups handle it beautifully, and nobody ever finds out it was your robot.",
            "success": "The caretaker takes it apart with a spanner. You stay well out of it.",
            "mild_success": "It's dealt with, but it sends you postcards from the scrapyard.",
            "mild_failure": "Everyone knows it was yours. You're on bike shed duty for a month.",
            "failure": "Your parents get a bill for the damage, and a very long letter.",
            "critical_failure": "You run straight into the robot, which had been expecting this.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
