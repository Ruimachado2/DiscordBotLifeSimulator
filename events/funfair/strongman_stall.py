# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_strongman_pupil [funfair/strongman_pupil.py]: teach_him_the_knack on a big win (in 4 to 14 days)
# --- End of story links ---

# The Knack, Two Goes a Coin

EVENT = {
    "id": "fair_strongman_stall",
    "title": "The Knack, Two Goes a Coin",
    "description": "The strongman has put up a stall. The sign says LEARN THE WRIST, taught by the pupil of a master. There's a painting of you. It has enormous forearms.",
    "after": {
        "event": "fair_strongman_pupil",
        "option": "teach_him_the_knack",
        "outcome": "big_win",
        "in_days": [4, 14],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Make a guest appearance",
            "description": "Give the people the wrist.",
            "critical_success": "The bell flies clean off the pole and the whole fair cheers. He splits a bulging takings bag with you.",
            "success": "You ring it with one hand while eating a bun. The queue doubles.",
            "mild_success": "It rings, faintly.",
            "mild_failure": "You're nothing like the painting, and people say so.",
            "failure": "You miss in front of your own portrait.",
            "critical_failure": "The mallet head comes off and goes through the tombola, which you pay for.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask for your share",
            "conduct": "selfish",
            "description": "It's your wrist.",
            "critical_success": "He hands over half without a murmur and weeps about loyalty.",
            "success": "He agrees that's fair and pays up in coins.",
            "mild_success": "You're paid in coppers and a few free goes.",
            "mild_failure": "He explains how much it costs to run a stall.",
            "failure": "He renames it THE STRONGMAN'S OWN WRIST.",
            "critical_failure": "He challenges you for the rights and you lose your bus fare on the bet.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Admire the painting and go",
            "description": "Leave him to it.",
            "critical_success": "He runs after you with the painting. It's yours. It barely fits through the door and you love it.",
            "success": "It's a very flattering likeness. You walk home taller.",
            "mild_success": "You give it a nod.",
            "mild_failure": "A child asks why your arms are so small in person.",
            "failure": "He spots you and makes a speech.",
            "critical_failure": "The painting falls on you.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-XS"},
            "critical_failure_effects": {"health": -30},
        },
    ],
}
