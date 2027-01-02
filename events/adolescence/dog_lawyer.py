# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_dog_lawyer_thirty [adolescence/dog_lawyer_thirty.py]: represent_yourself on extreme failure (next day)
# --- End of story links ---

# The Curfew Tribunal

EVENT = {
    "id": "rebel_dog_lawyer",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "The Family Court",
    "description": (
        "You now have to be home earlier, and you've had enough of it. You've decided to fight the rule properly, in a family court at the kitchen table.\n\nYour dad is speaking for your parents. You have hired the family dog, Biscuit, as your lawyer. He has a tie on. He seems very sure of himself."
    ),
    "options": [
        {
            "label": "Let Biscuit lead the case",
            "description": "He's a very good boy. A very good lawyer, too.",
            "critical_success": "Biscuit's final speech is a single, heartbreaking whimper. Your dad gives in. The rule is gone. Biscuit gets a sausage.",
            "success": "Biscuit's big eyes win the day. You can now stay out until midnight.",
            "mild_success": "Biscuit wins you half an hour, then eats the evidence.",
            "mild_failure": "Biscuit falls asleep during your dad's first speech. The court will finish another day.",
            "failure": "Biscuit switches sides for a biscuit. Of course he does. It's in his name.",
            "critical_failure": "Biscuit is in big trouble for licking the judge (your mum). You now have to be home by 7pm.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Represent yourself",
            "description": "With a slideshow.",
            "critical_success": "Your slideshow has charts, sound effects and a tasteful transition. Your parents give you a later curfew and a standing ovation.",
            "success": "Your argument is clear and convincing. You can now stay out until eleven.",
            "mild_success": "Your parents agree to 'think about it', which is the same as a no but kinder.",
            "mild_failure": "The slideshow crashes. You spend twenty minutes trying to restart the laptop while everyone watches.",
            "failure": "Slide nine is a photo you did not mean to include. The court is over.",
            "critical_failure": "You show the list of websites you've visited by mistake. You're not allowed out until you're thirty. Your parents are very serious about it. The years go by in your bedroom, one sigh at a time.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            # Grounded until thirty: no events for the missing years, and
            # nothing left in the tank (the next card, dog_lawyer_thirty.py,
            # is the day it ends).
            "critical_failure_effects": {"happiness": "=0", "social": "=0", "fitness": "=0"},
            "critical_failure_sets": {"age": 30},
        },
        {
            "label": "Call your nan as a surprise witness",
            "description": "She always takes your side.",
            "critical_success": "Nan tells a story about your dad secretly going out at night in 1993. His case falls apart. You can stay out later and she gives you a fiver.",
            "success": "Nan backs you up beautifully. Your dad doesn't stand a chance.",
            "mild_success": "Nan supports you, but then talks about her hip for forty minutes.",
            "mild_failure": "Nan sides with your dad, then gives you a toffee to make up for it.",
            "failure": "Nan thinks it's a quiz night and keeps answering the wrong questions.",
            "critical_failure": "Nan reveals she's been the one reporting your late nights all along. The betrayal is total.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": 5},
        },
        {
            "label": "Make a deal with them",
            "key": "settle_out_of_court",
            "description": "Offer to do the washing up for a week.",
            "critical_success": "Your parents are so touched that they let you stay out later and do the washing up themselves.",
            "success": "A fair deal. A week of dishes for an extra hour.",
            "mild_success": "You get the extra hour, but also the bins.",
            "mild_failure": "You do the washing up for a week, and they forget what it was for.",
            "failure": "You break the good gravy boat on the first night. Deal off.",
            "critical_failure": "You do the dishes for a week, the dishwasher feels you've taken its job and floods the kitchen to complain. Word spreads through every machine in the house. The kettle will not look at you.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_sets": {"rep": {"appliances": "-3"}},
        },
    ],
}
