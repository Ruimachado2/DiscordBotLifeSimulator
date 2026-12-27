# The Petition Against the Fair

EVENT = {
    "id": "fair_noise_petition",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Petition Against the Fair",
    "description": (
        "{neighbour} is on your step with a clipboard. The fair's organ has played the same "
        "tune four hundred times, and {neighbour} wants it gone."
    ),
    "conditions": {"cast": {"neighbour": "met"}},
    "options": [
        {
            "label": "Sign it",
            "description": "That tune has to stop.",
            "critical_success": "Yours is the signature that tips it. The organ learns a second tune and the whole street thanks you.",
            "success": "{neighbour} is deeply grateful and the organ is turned down a notch.",
            "mild_success": "The organ is moved ten yards. It's something.",
            "mild_failure": "The petition is received, and the organ plays louder while it's read.",
            "failure": "The stallholders find the list and yours is the only name they can read.",
            "critical_failure": "The organ is moved directly under your window as a compromise.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "sets": {"cast": {"neighbour": "+1"}, "rep": {"neighbours": "+1"}},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Defend the fair",
            "description": "It's only here a week.",
            "critical_success": "You speak so movingly of candyfloss that {neighbour} tears up the petition and goes on the waltzers.",
            "success": "{neighbour} grumbles but puts the clipboard away. The fair folk send round a bag of treats.",
            "mild_success": "{neighbour} agrees to give it until the weekend.",
            "mild_failure": "You argue on the step until the organ drowns you both out.",
            "failure": "{neighbour} writes your name on a separate page and underlines it.",
            "critical_failure": "{neighbour} starts a second petition, about you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Hum it at them",
            "description": "You can't get it out of your head.",
            "critical_success": "{neighbour} joins in with the harmony. Neither of you mentions this ever again, but you're closer for it.",
            "success": "{neighbour} is so unnerved that they go home without a signature.",
            "mild_success": "{neighbour} frowns, hums two notes by accident and leaves.",
            "mild_failure": "You can't stop humming for the rest of the day.",
            "failure": "{neighbour} takes it as mockery, which it was.",
            "critical_failure": "The tune gets stuck in both of you, and {neighbour} holds you personally responsible.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
    ],
}
