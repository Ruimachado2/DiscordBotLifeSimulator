# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rel_waffles_verdict [relationships/waffles_returns.py]: get_a_dog_first (in 3 to 8 days), if its conditions hold
# --- End of story links ---

# The Baby Question

EVENT = {
    "id": "rel_baby_question",
    "stages": ["young_adult", "adult"],
    "max_age": 45,
    "conditions": {"partner": ["dating", "married"], "children": {"max": 1}},
    "weight": 7,
    "title": "The Baby Question",
    "description": (
        "{partner} is holding a friend's baby at a barbecue. The baby "
        "grabs their nose and laughs. {partner} looks at you.\n\n"
        "You know exactly what that look means. So does everyone at the "
        "barbecue. Someone's uncle gives you a thumbs up."
    ),
    "options": [
        {
            "label": "Let's have a baby",
            "description": "Sleep is overrated anyway.",
            "critical_success": "Nine months later a calm, cheerful baby arrives who sleeps through the night from day one. Nobody at the barbecue believes you.",
            "success": "Nine months later, a tiny, furious person arrives and immediately sneezes on you. You've never been happier.",
            "mild_success": "A baby arrives nine months later, along with heartburn, a pram that won't fold and a lifelong fear of the word 'teething'. Worth it, mostly.",
            "mild_failure": "Not this time. You agree to keep trying, and {partner} quietly puts the tiny socks back in the drawer.",
            "failure": "It doesn't happen this time. You spend a lot of money on baby books you're now keeping 'just in case'.",
            "critical_failure": "It doesn't happen, but the barbecue uncle has told everyone it did. You receive forty congratulations cards and a hand-knitted blanket.",
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "Nine months later, a tiny, furious person arrives. {child} inspects them, asks for a receipt and then refuses to put them down.",
                    "mild_failure": "Not this time. {child}, who has been making posters asking for a baby brother or sister, takes it badly.",
                }
            ],
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "stress": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"children": "+1"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Adopt",
            "description": "There's a kid out there who needs a home.",
            "critical_success": "The agency calls on the first day. Your new child arrives with a handwritten card thanking you for choosing them. You cry for a week.",
            "success": "After months of paperwork you bring home a child who instantly reorganises your kitchen. They're perfect.",
            "mild_success": "You bring home a wonderful child, plus a shoebox of forms you'll apparently be filling in until they're thirty.",
            "mild_failure": "The paperwork gets lost twice and the fees go up, but at last a child comes home with you. They call you 'the new people' for a while.",
            "failure": "The paperwork takes forever and costs a fortune, but one day the call comes. You're parents.",
            "critical_failure": "The agency files your forms under 'goats'. After a year of appeals and one confused farmer, the right call finally comes. You're parents.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "-M", "happiness": "+L", "stress": "+S"},
            "sets": {"children": "+1"},
            "failure_sets": {"children": "+1"},
        },
        {
            "label": "Get a dog first",
            "description": "A practice baby. With fur. The papers say something else, but it only answers to Waffles.",
            "critical_success": "Waffles turns out to be house-trained, gentle and somehow able to fetch the post. The neighbours ask Waffles for advice.",
            "success": "You bring home a scruffy dog called Waffles. Waffles is a lot. You love Waffles.",
            "mild_success": "Waffles is perfect, except for howling at the microwave every evening. You've started howling back. It's a bonding thing.",
            "mild_failure": "Waffles eats one shoe from every pair you own. You keep Waffles. You now walk around in mismatched trainers.",
            "failure": "Waffles eats the sofa on the first day. You keep Waffles. You do not keep the sofa.",
            "critical_failure": "Waffles eats the sofa, the curtains and half the kitchen door. You keep Waffles. Waffles, as far as anyone can tell, keeps you.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "money": "-XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
        },
        {
            "label": "Not right now",
            "description": "Maybe one day.",
            "critical_success": "You have the most honest chat of your relationship. {partner} agrees, hugs you, and you go and eat the rest of the barbecue in peace.",
            "success": "You have an honest chat and agree to wait. {partner} seems relieved too, honestly.",
            "mild_success": "You agree to wait, mostly. {partner} still lingers a little too long in the baby aisle at the supermarket.",
            "mild_failure": "{partner} says it's fine in the voice that means it isn't. The barbecue uncle sighs loudly.",
            "failure": "{partner} is disappointed. The barbecue uncle gives you a thumbs down.",
            "critical_failure": "You say 'not right now' into the barbecue's karaoke microphone by accident. {partner} is crushed and the whole garden boos.",
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "You have an honest chat and agree to wait. {pet} climbs into your lap as if to say the position of baby is taken.",
                    "mild_failure": "{partner} says it's fine, and then spends the evening cradling {pet} and looking at you over its head.",
                }
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
        },
    ],
}
