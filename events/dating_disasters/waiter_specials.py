# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_waiter_specials [dating_disasters/after_date_waiter_specials.py]: comfort_the_waiter on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Waiter's Specials

EVENT = {
    "id": "date_waiter_specials",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Waiter's Specials",
    "description": (
        "You've finally got a date at a nice restaurant. Your waiter arrives "
        "to read the specials. He has been heartbroken, recently, and the "
        "specials are now a three-act poem.\n\n"
        "Tonight's soup is 'the colour of a closed door'. Your date is "
        "gripping the menu like a rail on a ferry."
    ),
    "options": [
        {
            "label": "Order the soup",
            "description": "Get stuck in. Closed door and all.",
            "critical_success": "The soup is the best you've ever tasted. The waiter weeps with gratitude and your date is charmed by your bravery and your appetite.",
            "success": "The soup is lovely, and so is your date's reaction. You both end up telling the waiter he's doing very well.",
            "mild_success": "The soup is mostly fine. A little sad on the finish, but fine.",
            "mild_failure": "The soup is cold and mournful. Your date asks if that's normal. It isn't.",
            "failure": "The soup comes with a small, damp, handwritten sonnet. Your date reads it aloud. It is about you.",
            "critical_failure": "The waiter sits at your table and cries into your soup while your date quietly leaves through the kitchen.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Comfort the waiter",
            "conduct": "kind",
            "description": "He needs a hug, or at least a napkin.",
            "critical_success": "Your kindness is so moving that the waiter proposes a toast. The whole restaurant joins in, and your date holds your hand under the table.",
            "success": "You listen to the waiter's whole story. Your date is impressed and the dessert is on the house.",
            "mild_success": "The waiter feels a bit better and your date thinks you're sweet. The starters are cold.",
            "mild_failure": "The waiter gets so cheerful he shows you eleven photographs. The date is half over.",
            "failure": "You say something clumsy about 'plenty more fish', and the waiter fetches a fish tank to prove a point.",
            "critical_failure": "The waiter breaks down completely and the manager asks you to leave. The date follows, six paces behind.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["mood_heartbroken"]},
                    "critical_success": "You tell him yours. He tells you his. Your date hands round napkins and says they've never met anyone so honest on a first date.",
                    "success": "One broken heart knows another. You and the waiter have a very good cry, and dessert is on the house.",
                    "failure": "You start on your own heartbreak and cannot stop. Your date and the waiter comfort each other instead.",
                }
            ],
        },
        {
            "label": "Pretend you've heard it before",
            "description": "Nod seriously. Say 'the door one, yes'.",
            "critical_success": "You and the waiter share a quiet moment of understanding. Your date thinks you're deeply cultured and asks for your number.",
            "success": "The waiter is thrilled you recognise his work. Your date is impressed, and confused.",
            "mild_success": "The waiter gives you a small nod. Your date gives you a small frown.",
            "mild_failure": "The waiter asks you which line is your favourite. You pick the wrong one.",
            "failure": "The waiter quizzes you on the poem, and you fail it with your date watching.",
            "critical_failure": "The waiter says he has never written that poem before tonight. He accuses you of lying, loudly, in a rhyme.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Order the burger",
            "description": "Nothing is a poem if it's a burger.",
            "critical_success": "The burger arrives with a perfectly normal bun and the waiter, relieved, says nothing at all. It is the best date of your year.",
            "success": "The burger is delicious. Your date orders the same, and you bond over the plainest meal in the building.",
            "mild_success": "The burger is fine. The waiter hums quietly in the background.",
            "mild_failure": "The burger arrives with a small paper flag reading 'Lost'. Your date looks worried.",
            "failure": "The burger is cold, and the waiter says it's 'how it feels'. Your date orders another bottle of water.",
            "critical_failure": "The burger has a line of poetry spelled in ketchup. It is a very sad line. You eat it quickly.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
