# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   date_biscuit_again [dating_disasters/biscuit_again.py]: pretend_biscuit_is_yours on a win (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# The Borrowed Dog

EVENT = {
    "id": "date_borrowed_dog",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Borrowed Dog",
    "description": (
        "On your last date you hinted that you were 'a dog person'. You are "
        "not. You are a person who has once seen a dog.\n\n"
        "Today's walk in the park is in ten minutes. You have borrowed a "
        "spaniel called Biscuit from a woman at the bus stop, who gave you "
        "no instructions and left very quickly."
    ),
    "options": [
        {
            "label": "Pretend Biscuit is yours",
            "conduct": "shifty",
            "description": "Say it with confidence. Dogs can smell lies, but dates can't.",
            "critical_success": "Biscuit sits, rolls over and fetches your date's glove. Your date says you have clearly trained him beautifully. You have not trained anything.",
            "success": "Biscuit trots beside you like a gentleman. Your date asks his age and you say 'about six' and are not wrong.",
            "mild_success": "Biscuit behaves for most of the walk, apart from one enormous roll in something. Your date finds it sweet.",
            "mild_failure": "Biscuit ignores everything you say and answers only to a whistle from a man by the pond. Your date raises an eyebrow.",
            "failure": "Biscuit hauls you into a flowerbed. Your date asks what his favourite treat is and you say 'dog'.",
            "critical_failure": "Biscuit's real owner appears and shouts 'there he is!' across the whole park. Your date watches you hand him over like a stolen handbag.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "Living with {pet} has taught you which end is which. Biscuit trots beside you like a gentleman and your date suspects nothing.",
                    "mild_success": "Biscuit sniffs you, smells {pet} and is offended, but keeps up appearances.",
                    "failure": "Biscuit smells {pet} on your coat and hauls you into a flowerbed to discuss it.",
                }
            ],
        },
        {
            "label": "Confess immediately",
            "conduct": "honest",
            "description": "Honesty. Awkward, but honest.",
            "critical_success": "Your date laughs so hard they snort, then says nobody has ever borrowed a dog for them before. It is the nicest thing anyone has done by accident.",
            "success": "Your date finds it hilarious and takes Biscuit's lead. You take turns being the person he drags.",
            "mild_success": "Your date is amused rather than impressed, but the walk goes well and Biscuit does most of the talking.",
            "mild_failure": "Your date says 'right' in a flat voice, then spends the walk talking to Biscuit instead of you.",
            "failure": "Your date says lying about being a dog person is a red flag in a world full of red flags and walks Biscuit to the gate alone.",
            "critical_failure": "Your date says they cannot date a dog thief, and posts a lost-dog notice just to be safe. It is addressed to you.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Let Biscuit lead",
            "description": "He knows where he is going. Probably.",
            "critical_success": "Biscuit leads you straight to an ice cream van and sits politely. Your date buys two cones and a small one for the dog, and calls it the best walk ever.",
            "success": "Biscuit finds the prettiest corner of the park and a bench with a view. You have a lovely chat and nobody notices who is leading whom.",
            "mild_success": "Biscuit takes you on a long scenic route that ends at a bin. Your date enjoys the exercise.",
            "mild_failure": "Biscuit leads you through a muddy ditch. Your date holds your coat and says nothing for a long time.",
            "failure": "Biscuit finds a ducks' pond and a goose's feelings in a single run. Your date retreats, covered in water.",
            "critical_failure": "Biscuit leads you straight back to his owner's front door, two streets away, and scratches until she opens it. Your date is waiting at the gate.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "standing": {"failure": {"geese": "-1"}},
        },
        {
            "label": "Cancel and have a quiet evening in",
            "description": "Return Biscuit, text a vague excuse, eat toast.",
            "critical_success": "Biscuit's owner gives you a tin of shortbread as thanks. You eat it in front of an old film and feel remarkably at peace.",
            "success": "You return Biscuit with a quick apology and spend the evening at peace. Toast is excellent when nobody is judging you.",
            "mild_success": "You return Biscuit and send a vague text. Your date replies with a thumbs up and you take that as forgiveness.",
            "mild_failure": "Biscuit refuses to go back to his owner and you spend an hour pulling on his lead at the bus stop.",
            "failure": "Your excuse is that you have a cold. Your date sees you buying dog treats at the shop in the same afternoon.",
            "critical_failure": "You text the wrong person, the woman at the bus stop, an apology and a request for another dog. She blocks you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
    ],
}
