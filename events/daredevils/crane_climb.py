# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   daredevil_cone_on_the_news [daredevils/crane_cone_news.py]: climb_to_the_very_top, climb_just_to_the_cab on a win (in 3 to 9 days)
# --- End of story links ---

# Climbing the building-site crane to put a traffic cone on top.

EVENT = {
    "id": "dare_crane_climb",
    "title": "The Cone on the Crane",
    "description": (
        "There's a crane on the new building site, the tallest thing in town, and tradition "
        "says somebody has to put a traffic cone on top of it. Nobody remembers starting "
        "this tradition. {name} has been handed the cone. It's quite a big cone.\n\n"
        "The site's security guard is asleep in his hut, snoring like a tractor."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Climb to the very top",
            "description": "The cone goes on the tip of the arm. Tradition.",
            "critical_success": "You place the cone on the very tip as the sun comes up. It's still there years later. They call it {name}'s Hat.",
            "success": "The cone goes on top. You climb down to a crowd of cheering mates. History made.",
            "mild_success": "You get the cone two-thirds of the way up and wedge it there. It still counts, just.",
            "mild_failure": "You get halfway up and freeze. The fire brigade gets you down by breakfast.",
            "failure": "You slip on a wet rung and slide down most of the ladder.",
            "critical_failure": "The cone catches the wind like a sail.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Put a traffic cone on top of a crane and the wind took them both",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Climb just to the cab",
            "description": "The cab's high enough to count. Surely.",
            "critical_success": "You reach the cab and find the keys. You don't use them, but you spin the crane round once for the photo. Iconic.",
            "success": "You leave the cone on the cab roof. Good enough, everyone agrees.",
            "mild_success": "You get near the cab and leave the cone on a ledge. It's sort of up there.",
            "mild_failure": "You drop the cone. It wakes the guard.",
            "failure": "You lose your grip on the ladder and land on a pile of sand.",
            "critical_failure": "You reach the cab and accidentally start the crane.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Accidentally started a crane from the inside",
        },
        {
            "label": "Put the cone on the guard's hut",
            "description": "It's a lower tradition, but a tradition.",
            "critical_success": "The guard wakes up, sees the cone and laughs so hard he shows everyone his secret snack stash.",
            "success": "The cone sits proudly on the hut. It's a smaller legend, but a safe one.",
            "mild_success": "The cone falls off once. Second try, it stays.",
            "mild_failure": "The guard wakes up and chases you off the site.",
            "failure": "The guard catches you and makes you sweep the site till dawn.",
            "critical_failure": "The guard rings your mum.",
            "checks": {"stress": -1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Return the cone to the roadworks",
            "conduct": "honest",
            "description": "It belongs to a hole in the road somewhere.",
            "critical_success": "The roadworks foreman is so grateful he gives you a hi-vis jacket and twenty quid.",
            "success": "You put the cone back. A small hole in the road is safe again.",
            "mild_success": "You put it back on the wrong hole. Close enough.",
            "mild_failure": "Your mates call you 'Cone Monitor' all week.",
            "failure": "You're stopped by a policeman who thinks you're stealing it.",
            "critical_failure": "You fall in the hole the cone was meant to guard.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": 20},
        },
        {
            "label": "Fly it up with the leaf blowers",
            "description": "The jetpack. At last, a job for it.",
            "conditions": {"flags": ["item_leaf_blower_jetpack"]},
            "critical_success": "You rise past the cab, place the cone without touching a rung and descend to a standing ovation. The guard salutes.",
            "success": "You roar up, drop the cone neatly on top and land in the sand. Nobody has to climb anything.",
            "mild_success": "The cone goes on at an angle. You land in next door's skip.",
            "mild_failure": "The petrol gives out halfway and you glide, noisily, into the fence.",
            "failure": "The blowers blow the cone clean off the site and you after it.",
            "critical_failure": "You circle the crane four times, unable to stop, waving.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
    ],
}
