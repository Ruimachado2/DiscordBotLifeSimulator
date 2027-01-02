# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_tea_tasting [alien_abduction/alien_tea_tasting.py]: argue_about_milk_first_or_last on extreme success (in 1 to 3 days)
# --- End of story links ---

# The milk debate spreads (after a natural 20 on "Argue about milk first or
# last" in alien_tea_tasting): another alien turns up wanting milk.

EVENT = {
    "id": "alien_milk_request",
    "title": "Could I Borrow Some Milk?",
    "description": (
        "There is a knock at the door. A second alien stands on the step in a "
        "dressing gown, holding an empty jug. It has been following your milk "
        "argument from two star systems away, has picked a side, and has "
        "only just realised it has no milk.\n\n"
        "'Just a drop,' it says. The jug holds about forty pints."
    ),
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "alien_tea_tasting",
        "option": "argue_about_milk_first_or_last",
        "outcome": "critical_success",
        "in_days": [1, 3],
    },
    "options": [
        {
            "label": "Fill the jug at the corner shop",
            "description": "Forty pints. The shopkeeper will have questions.",
            "critical_success": "The alien is so touched that it pays you back on the spot, in real money, with a very generous tip for the walking.",
            "success": "You wheel the milk home in a trolley. The alien hugs the jug, then you, and calls you the best neighbour in the galaxy.",
            "mild_success": "You manage about half the jug. The alien says half is a very good amount and means most of it.",
            "mild_failure": "The shop only has four pints. The alien peers into the jug for a long time.",
            "failure": "You get all forty pints home and one splits in the hall. The alien helps mop, badly.",
            "critical_failure": "It is all goat's milk. The alien takes one sip, goes very quiet and leaves without its jug.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+S"},
            "critical_success_effects": {"money": "+M"},
        },
        {
            "label": "Share what's in your fridge",
            "conduct": "kind",
            "description": "There is half a pint. It may still be good.",
            "critical_success": "Half a pint turns out to be exactly right. The alien weeps, takes notes and names a small moon after your fridge.",
            "success": "The alien treats your half pint like treasure and stays for a cup. It is a lovely afternoon.",
            "mild_success": "The alien accepts the half pint politely and leaves you an empty jug to look after.",
            "mild_failure": "The milk is starting to go sour. The alien sniffs it and writes something short.",
            "failure": "The milk comes out in lumps. The alien apologises to you, which is worse.",
            "critical_failure": "The lumps move. The alien calls its embassy from your kitchen and you spend the evening filling in forms.",
            "checks": {"happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Send it to Doreen at number 14",
            "description": "Doreen always has milk. Doreen also has opinions.",
            "critical_success": "Doreen and the alien get on wonderfully. She sends round a cake to say thank you for the company.",
            "success": "Doreen fills the jug from somewhere and asks no questions. You both agree never to discuss it.",
            "mild_success": "Doreen lends a pint and a lecture. The alien seems to enjoy the lecture more.",
            "mild_failure": "Doreen is out. The alien waits on your sofa for two hours, sighing.",
            "failure": "Doreen insists the milk goes in the cup first. The argument can be heard at the end of the street, and it is somehow your fault.",
            "critical_failure": "Doreen declares your house a milk embassy. A queue of aliens with jugs has formed by teatime.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Explain that you only lend sugar",
            "description": "A neighbour has to draw the line somewhere.",
            "critical_success": "The alien is deeply impressed by a planet with rules this precise. It thanks you, bows and goes to study sugar instead.",
            "success": "The alien nods, writes 'sugar only' in a notebook and leaves quite happily.",
            "mild_success": "The alien accepts a cup of sugar it did not want and carries it off in the jug.",
            "mild_failure": "The alien stays on the step, holding the jug, until you feel dreadful.",
            "failure": "The alien's lip wobbles. You close the door and hear it crying quietly for an hour.",
            "critical_failure": "The alien files a complaint about unneighbourly conduct. It is read aloud on three star systems.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
        },
    ],
}
