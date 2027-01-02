# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_weigh_in [allotments/weigh_in.py]: feed on a win (in 2 days)
# --- End of story links ---

# A Marrow Called Destiny

EVENT = {
    "id": "allot_marrow_destiny",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Marrow Called Destiny",
    "description": (
        "You have been left in charge of one giant vegetable, a marrow, and it is growing far too fast. The yearly vegetable show is days away and people have started waiting by the fence."
    ),
    "options": [
        {
            "label": "Feed it something special",
            "description": "A secret recipe. Mostly dark beer and seaweed.",
            "key": "feed",
            "critical_success": "It doubles overnight and hums contentedly. Grown men weep at the fence.",
            "success": "The marrow swells magnificently. It is definitely going to the show.",
            "mild_success": "It grows well, though in a slightly banana shape. Still show material.",
            "mild_failure": "It sulks and stops growing. You may have overdone the seaweed.",
            "failure": "It splits down the middle with a noise like a sigh.",
            "critical_failure": "Destiny swells, shudders and goes off with a bang they hear two towns away. A large piece of marrow gets you. It was, after all, Destiny.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "deadly": "Blew up a giant marrow called Destiny",
        },
        {
            "label": "Sing to it at night",
            "description": "In a sleeping bag, beside the marrow.",
            "critical_success": "The marrow thrives, and a passing talent spotter rather likes your voice.",
            "success": "You bond deeply. It seems rounder for the company.",
            "mild_success": "It grows a little. You grow a cough.",
            "mild_failure": "Other plot holders find you asleep cuddling it.",
            "failure": "The marrow visibly shrinks during the chorus.",
            "critical_failure": "You are woken by the committee, with photographs.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "social": "-S"},
        },
        {
            "label": "Cook it while you're ahead",
            "description": "No show, no heartbreak. Stuffed marrow tonight.",
            "critical_success": "It is the finest stuffed marrow ever made and you invite half the plots. Legends are born.",
            "success": "A hearty dinner. You feel free of the pressure of fame.",
            "mild_success": "It is edible. Marrow generally is, only just.",
            "mild_failure": "It won't fit in the oven, so you cook it in instalments until midnight.",
            "failure": "It tastes of warm water and disappointment.",
            "critical_failure": "The knife sticks, the marrow rolls, and the kitchen table does not survive.",
            "difficulty": "easy",
            "effects": {"health": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
