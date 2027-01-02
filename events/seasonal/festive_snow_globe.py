# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   season_festive_snowman_postcard [seasonal/snowman_postcard.py]: befriend_the_tiny_snowman on a win (in 3 to 8 days)
# --- End of story links ---

# Trapped in a Snow Globe

EVENT = {
    "id": "season_festive_snow_globe",
    "season": "festive",
    "weight": 2,
    "title": "Snowed In (Literally)",
    "description": (
        "You pick up a pretty Christmas snow globe at the December market "
        "and give it a shake. There is a flash, a jingle and a smell of "
        "cinnamon.\n\n"
        "You are now inside the snow globe. It's very small, very glittery "
        "and the snow never stops. A tiny snowman is staring at you. "
        "Outside, a giant face peers in through the glass."
    ),
    "options": [
        {
            "label": "Shake your way out",
            "description": "If shaking got you in, shaking can get you out.",
            "critical_success": "You jump up and down so hard the globe rolls off the stall, bounces down the street and pops open at your front door. You step out, sparkling, right on time for tea.",
            "success": "You rock the globe until it tips over and the lid pops off. You tumble out onto the market cobbles, full-sized and only slightly glittery.",
            "mild_success": "You get out, but you're still covered in fake snow. For the rest of December you leave a trail of glitter wherever you go.",
            "mild_failure": "You rock the globe so much you get seasick. You escape eventually, but you're green until Boxing Day.",
            "failure": "The globe rolls off the stall and under a mince pie van. You bounce around inside for hours before a child finds you and shakes you again. And again.",
            "critical_failure": "The globe falls into a box marked 'SOLD'. You spend three days on someone's mantelpiece being shaken by their grandparent every evening at six.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -20, "stress": "+M"},
        },
        {
            "label": "Befriend the tiny snowman",
            "description": "It's been in here for years. It must know the way out.",
            "critical_success": "The snowman turns out to be a retired wizard. Grateful for the company, they grant you a wish, send you home and stuff your pockets with golden coins that never melt.",
            "success": "The snowman shows you a secret door behind the plastic tree. You hug goodbye and step out into the market, warm and cheerful.",
            "mild_success": "The snowman knows the way out but insists you stay for a cup of snow first. You get home late, with a brain freeze and a friend.",
            "mild_failure": "The snowman is friendly but only speaks in jingles. You learn nothing useful and hum 'Jingle Bells' for a week once you finally escape.",
            "failure": "The snowman is grumpy and spends the whole time complaining about the glitter. You escape only when the shopkeeper finally opens the globe, hours later.",
            "critical_failure_effects": {"happiness": -25},
            "critical_failure": "The snowman takes your place in the real world and leaves you holding a carrot nose. By the time you swap back, they have eaten all your Christmas biscuits.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_success_effects": {"money": 250},
        },
        {
            "label": "Wave for help",
            "description": "Someone out there must notice a tiny person.",
            "critical_success": "A passing child spots you, gasps and gently opens the globe. You're out in seconds, and the stall owner gives you a free mulled wine for the trouble.",
            "success": "A kind stranger spots your frantic waving, unscrews the base and lets you out. You both laugh about it over a hot chocolate.",
            "mild_success": "Someone notices you eventually, but only after buying the globe. You're released at their house and have to walk home in the snow.",
            "mild_failure": "People do notice you, but they think you're a clever robot toy. A crowd gathers to film you. You're out by evening and a little bit famous online.",
            "failure": "Nobody notices. The stall packs up for the night and you spend it in a box next to a nutcracker who does not stop talking.",
            "critical_failure": "You're mistaken for a Christmas decoration and put in the shop window. You spend a week waving at shoppers before the owner finally checks the price tag.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+L"},
            "critical_failure_effects": {"stress": "=100"},
        },
        {
            "label": "Enjoy the snow globe life",
            "description": "Free snow. No bills. Why leave?",
            "critical_success": "You build a perfect tiny snow fort, sledge down the plastic hill and have the most relaxing Christmas of your life. When you finally pop out, you feel years younger.",
            "success": "You make snow angels, have a snowball fight with the snowman and pop out the next morning refreshed and glowing.",
            "mild_success": "It's peaceful in there, though the snow gets everywhere. You leave relaxed, but you're finding glitter in your ears until January.",
            "mild_failure": "The endless snow is pretty for an hour, then very cold. You come out with a runny nose and a fear of tiny houses.",
            "failure": "You lose track of time. When you finally get out, you've missed two days and the Christmas party. Everyone assumed you'd emigrated.",
            "critical_failure": "You relax so hard you freeze solid. A shopkeeper thaws you on the radiator. You're fine, but you sneeze snowflakes until New Year.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
        },
    ],
}
