# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   gnome_old_habits [gnome/old_habits.py]: any option on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# A way out: the judges of Best Kept Lawn arrive.

EVENT = {
    "id": "gnome_best_kept_lawn",
    "title": "Best Kept Lawn",
    "forms": ["gnome"],
    "weight": 1,
    "weight_grows": 4,
    "description": "The judges are here. There are three of them, in matching jackets, and one has a ruler for the grass. Everyone knows the old story: the best gnome in the show may have one wish.\n\nThe one with the ruler bends down to look at you.",
    "options": [
        {
            "label": "Shine",
            "description": "Chin up. Rod out. Shine.",
            "critical_success": "The highest marks in the history of the county. You're human again, and they let you keep the rosette.",
            "success": "Best in show. You wish, and there you are, a person, in somebody's garden, in a hat.",
            "mild_success": "A narrow win over a stone otter. You make your wish, and stand up, stiff and covered in moss, as a person.",
            "mild_failure": "You get a special mention. It isn't enough to get your knees back.",
            "failure": "The ruler finds you a quarter of an inch too short.",
            "critical_failure": "A bird chooses this moment to go to the toilet on you. You lose points for 'texture'.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Let the lawn do the work",
            "description": "It's called Best Kept *Lawn*.",
            "critical_success": "One judge lies down on it and won't get up. You're all given a wish, and you know exactly what to do with yours: be human.",
            "success": "First prize for the lawn, and you're part of the lawn. It counts. You're human again.",
            "mild_success": "Second place comes with half a wish. You're human, but your feet stay concrete until bedtime.",
            "mild_failure": "The stripes are straight, but the edges let you both down.",
            "failure": "The lawn is praised. You're described as 'also there'.",
            "critical_failure": "There's a molehill. There wasn't a molehill this morning. There's another one.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Bribe the judge with your fishing rod",
            "description": "Slip it to him. Subtly.",
            "critical_success": "He'd wanted a rod like that since he was six. He'd have given you first prize anyway. You're human, and you both feel better.",
            "success": "'Best in show,' he says, much too fast. You're human before the others can count the votes.",
            "mild_success": "He slips it up his sleeve and ticks a box. You're human, and you don't meet each other's eyes.",
            "mild_failure": "He takes the rod and gives you nothing for it.",
            "failure": "He declines it in a loud voice, and you're moved behind the shed.",
            "critical_failure": "He holds it up and asks whose it is. The heron looks at you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "sets": {"form": "human"},
        },
    ],
}
