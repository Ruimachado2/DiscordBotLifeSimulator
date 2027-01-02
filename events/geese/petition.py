# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_petition [geese/after_geese_petition.py]: read_all_forty_pages_first on a win (in 2 to 8 days)
#   after_geese_petition_badly [geese/after_geese_petition_badly.py]: read_all_forty_pages_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Paperwork: the geese want your signature.

EVENT = {
    "id": "geese_petition",
    "title": "Sign Here, Please",
    "description": "A goose has set up a folding table on the pavement. On it are a clipboard, a saucer of ink and a petition forty pages long, written in small muddy prints.\n\nIt pushes the saucer towards you.",
    "options": [
        {
            "label": "Sign it",
            "description": "It's probably about ponds.",
            "critical_success": "You add your thumbprint. It's the thousandth signature, and the geese present you with a ribbon and three cheers, or honks.",
            "success": "It turns out to be about better benches by the water. It passes, and you get the credit.",
            "mild_success": "You sign. The goose carefully dries the ink and moves on to the next person.",
            "mild_failure": "You sign. It was a work list, and you're on it for Sunday.",
            "failure": "You sign. It was a petition against something you're very fond of.",
            "critical_failure": "You sign. You have volunteered to be the petition's spokesperson, in front of the whole town, today.",
            "conduct": "kind",
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Read all forty pages first",
            "description": "Always read the small webbed print.",
            "critical_success": "On page thirty-eight you find a spelling mistake. The geese are horrified, grateful and in your debt.",
            "success": "You follow most of it, ask a sensible question and earn a look of real respect.",
            "mild_success": "You get to page nine. The goose seems pleased that anyone tried.",
            "mild_failure": "You lose your place and have to start again. Twice.",
            "failure": "You smudge thirty pages with your tea. The goose watches you do it.",
            "critical_failure": "A gust of wind takes the whole petition into the canal. It was months of work, and everybody knows it was you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Sign it 'Mickey Mouse'",
            "description": "Who checks?",
            "critical_success": "The goose holds it to the light, then laughs so much it has to sit down. You've made a friend of sorts.",
            "success": "Nobody notices. The petition carries on with one very famous supporter.",
            "mild_success": "The goose frowns at it, shrugs and turns the page.",
            "mild_failure": "The goose checks. It holds out its wing until you sign properly.",
            "failure": "The goose compares your print with a huge book of footprints. There's a fuss.",
            "critical_failure_effects": {"social": -20, "stress": 20},
            "critical_failure": "Forging a signature is a very serious matter to geese. Posters of your face go up by the duck pond.",
            "conduct": "shifty",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say you're only passing",
            "description": "Keep walking.",
            "critical_success": "The goose respects a person with somewhere to be and gives you a boiled sweet for the road.",
            "success": "You slip by with a polite nod.",
            "mild_success": "You get away, though it follows you with its eyes to the corner.",
            "mild_failure": "The goose follows you to the next corner with the clipboard.",
            "failure": "The goose follows you all the way home and waits outside.",
            "critical_failure": "There are tables on every street. You're asked sixteen times before teatime.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
