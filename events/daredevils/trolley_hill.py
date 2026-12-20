# The classic: a shopping trolley, a big hill and no brakes.

EVENT = {
    "id": "dare_trolley_hill",
    "title": "The Trolley Run",
    "description": (
        "Someone has liberated a shopping trolley from the supermarket and wheeled it to the "
        "top of Gallows Lane, the steepest hill in town. There's a bend at the bottom, then a "
        "wall, then a canal. The trolley has one wonky wheel. A crowd is chanting {name}'s name.\n\n"
        "It is, everyone agrees, the worst idea anyone has ever had."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Ride it down",
            "description": "Get in. Hold on. Scream.",
            "critical_success": "You take the bend on two wheels, skid to a stop an inch from the wall and step out to thunderous cheers. Immortal.",
            "success": "You fly down the hill, bail out at the bend and roll onto the grass. Legend status confirmed.",
            "mild_success": "You make it down, mostly sideways. You're bruised but the crowd loves you.",
            "mild_failure": "The wonky wheel wins. You tip at the halfway point and skid down on your elbows.",
            "failure": "You reach the wall at roughly the speed of a moped.",
            "critical_failure": "You clear the wall. The trolley clears the canal. You don't.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Took the Gallows Lane bend in a shopping trolley",
            "sets": {"personality": {"daring": "+1"}},
            "failure_sets": {"personality": {"daring": "-1"}},
        },
        {
            "label": "Push someone else down it",
            "description": "Be the pit crew, not the driver.",
            "critical_success": "Your push is perfect and your mate does the run of the century. You share the glory and none of the bruises.",
            "success": "Good push. Your mate survives. Everyone agrees you have excellent technique.",
            "mild_success": "Your mate makes it down, wobbling. You both get some credit.",
            "mild_failure": "You push too hard and get dragged a few metres along the tarmac.",
            "failure": "You trip on the push and go down the hill after the trolley, on foot, very fast.",
            "critical_failure": "You fall into the trolley at the last second. Off you both go.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Fell into a shopping trolley they were pushing",
        },
        {
            "label": "Film it from a safe spot",
            "description": "Someone has to document history.",
            "critical_success": "Your video of the run is seen by half the country. You're more famous than the rider.",
            "success": "You get great footage. The group chat is yours for a week.",
            "mild_success": "Decent footage, if a bit shaky.",
            "mild_failure": "You forget to press record. Nobody lets you forget it.",
            "failure": "You film the whole thing in portrait, upside down.",
            "critical_failure": "The trolley comes for you. You were standing at the bottom.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Return the trolley to the supermarket",
            "description": "Get your pound back. Be the grown-up.",
            "critical_success": "The supermarket manager is so moved they give you a gift card and a job offer.",
            "success": "You wheel it back and get your pound. The crowd boos, but you're alive.",
            "mild_success": "You return it. The crowd calls you 'Mum' for a month.",
            "mild_failure": "The trolley's wonky wheel steers you into a hedge on the way.",
            "failure": "Security thinks you stole it in the first place.",
            "critical_failure": "The crowd follows you to the supermarket chanting 'boring'.",
            "checks": {"stress": -1},
            "effects": {"money": "+XS", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
