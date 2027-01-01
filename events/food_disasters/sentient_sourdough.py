# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_doughreen_day_out [food_disasters/doughreen_day_out.py]: adopt_it_as_family (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# The Starter Has Started

EVENT = {
    "id": "food_sentient_sourdough",
    "once": True,
    "title": "The Starter Has Started",
    "description": (
        "You've been feeding a sourdough starter in a jar for three weeks. "
        "This morning it burped, formed a small face and said, very "
        'clearly, "More flour, peasant."\n\n'
        "It has already escaped the jar and is now roughly the size of a "
        "labrador."
    ),
    "options": [
        {
            "label": "Bake it immediately",
            "description": "Strike while the oven is hot.",
            "critical_success": "You bake it to perfection. The loaf is golden, soft and wise, and gives a short thank-you speech before every slice. You've never felt healthier.",
            "success": "You wrestle it into the oven. The result is the finest loaf ever baked. It is still muttering, but very quietly, and it tastes incredible.",
            "mild_success": "You get it into the oven, but only half of it. You have one magnificent loaf and a smaller, very angry starter living behind the bread bin.",
            "mild_failure": "It escapes the oven halfway through baking. There's now a half-baked starter loose in the house, crusty on one side and still talking on the other.",
            "failure": "The starter rises out of the oven, through the ceiling and into your neighbour's bathroom. They are not pleased. Neither is the starter.",
            "critical_failure": "The starter rises through the ceiling, the roof and into the sky. It is now a small cloud over your street that rains crumbs and insults.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"health": "+M", "happiness": "+M"},
            "money_lost": {"critical_failure": "-L", "failure": "-M"},
            "standing": {"failure": {"neighbours": "-2"}},
        },
        {
            "label": "Adopt it as family",
            "description": "Give it a name. Maybe Doughreen.",
            "critical_success": "Doughreen becomes the best thing in your life. It bakes you a little loaf every Sunday and hums lullabies when you can't sleep.",
            "success": "Doughreen becomes a gentle, supportive presence in your life. It gives warm hugs, always smells lovely and is, officially, one of the family.",
            "mild_success": "Doughreen is lovely, but grows a bit every time you hug it. Your hallway is now mostly Doughreen.",
            "mild_failure": "Doughreen sulks. It refuses to come out of the airing cupboard and only communicates through passive-aggressive bubbles.",
            "failure": "Doughreen hits its teenage phase overnight, slams the fridge door and eats your entire cupboard out of spite.",
            "critical_failure": "Doughreen runs away, joins a gang of feral baguettes and comes back at 2 a.m. to eat your toaster. It doesn't even like toast.",
            "checks": {"happiness": 1, "stress": -1},
            "money_lost": {"critical_failure": -90, "failure": "-S"},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Enter it in a talent show",
            "description": "A talking bread? That's a winner.",
            "critical_success": "The starter does a stand-up set and an encore ballad. A talent scout signs you both on the spot, and the starter demands its own dressing room.",
            "success": "The starter sings a moving ballad about yeast. The judges weep. You take home first prize and a lifetime supply of butter.",
            "mild_success": "The starter sings beautifully, but only half the song. It wins third place and a voucher, then sulks in its jar for a week.",
            "mild_failure": "The starter sings, but only about flour. All of it. For twenty minutes. You get one confused round of applause.",
            "failure": "The starter gets stage fright and just sits there being dough. The audience boos. Someone throws a bread roll at it, which it eats.",
            "critical_failure": "The starter eats the microphone, the judges' table and one of the judges' shoes. You are banned from the venue and asked to pay for the shoe.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+M"},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Flee the kitchen",
            "description": "Lock the door. Order takeaway forever.",
            "critical_success": "The starter turns the locked kitchen into a cosy little bakery. A warm loaf appears under the door every morning, with a polite note.",
            "success": "You seal the kitchen and live happily on takeaway. Sometimes you hear it singing in there. It seems content.",
            "mild_success": "You seal the kitchen, but now you live entirely on takeaway. Your delivery driver knows your name, your moods and your favourite dip.",
            "mild_failure": "The starter learns to open the door, but only in daylight. You take to sleeping in the bath with the door locked, which is not restful.",
            "failure": "It slides under the door. You wake up at 3 a.m. with the starter sitting on your chest, whispering about gluten.",
            "critical_failure": "The starter follows you out and eats the takeaway, the menu and the delivery driver's helmet. It now sleeps in your bed. You sleep in the shed.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
        {
            "label": "Knead it into line",
            "description": "A master baker takes no cheek from dough.",
            "conditions": {"experiences": ["master_baker"]},
            "critical_success": "The starter calls you 'master' and asks to be your apprentice. Its first loaf is perfect.",
            "success": "Ten firm kneads and it remembers its manners. You get a splendid loaf and a polite jar of starter.",
            "mild_success": "It settles down, but mutters 'peasant' whenever your back is turned.",
            "mild_failure": "You wrestle it to a draw. It returns to the jar and keeps one of your rings.",
            "failure": "It kneads you back. You ache for days and smell of yeast.",
            "critical_failure": "It kneads back. It folds you in three, leaves you to prove under a tea towel and bakes you at two hundred and twenty. You come out with a lovely crust and no pulse.",
            "difficulty": "easy",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "money_lost": {"mild_failure": "-S"},
            "deadly": "Lost a kneading contest to a sourdough starter",
        },
    ],
}
