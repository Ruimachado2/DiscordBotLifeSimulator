# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_customer_survey [alien_abduction/customer_survey.py]: ask_what_the_prize_draw_is on high success (in 2 to 4 days)
# --- End of story links ---

# A free meal on Neptune (after alien_customer_survey, "Ask what the prize draw
# is", on a high success). A one-off trip: the lift home is already booked.

EVENT = {
    "id": "alien_neptune_burger",
    "title": "Free Meal on Neptune",
    "description": "The voucher says 'ONE (1) FREE MEAL, VALID AT ANY BURGER KRAKEN, TERMS APPLY'. The rules are written very small, in letters that crawl about. This morning a small grey alien turns up on your doorstep and taps its watch.\n\nBurger Kraken, Neptune: sixty-four floors, a drive-through for comets, and a sign that says 'Have it your way (within the laws of physics)'. The queue is mostly tentacles. The menu is mostly numbers.",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "alien_customer_survey",
        "option": "ask_what_the_prize_draw_is",
        "outcome": "success",
        "in_days": [2, 4],
    },
    "options": [
        {
            "label": "Order the Big Kraken meal",
            "description": "The picture shows a burger the size of a hubcap. It is moving slightly.",
            "critical_success": "The Big Kraken is the finest burger in the solar system. The manager comes out, shakes your hand with three of his hands, and tells you the next one is on him, forever. You will not be able to explain this to anyone.",
            "success": "The Big Kraken is huge, hot and a bit smug. You eat all of it. The onion rings are, apparently, former rings of Saturn. They're delicious.",
            "mild_success": "The Big Kraken is fine, once you've stopped it wriggling. The fries are very good. Nobody will say what they're made of.",
            "mild_failure": "The burger turns out to be made 'with what is in season' and tastes of ice. The fries are so cold it feels like they did it on purpose.",
            "failure": "Your Big Kraken comes with the 'Sea Surprise' sauce, and the surprise is a lot. You spend the lift home with your head out of the airlock door.",
            "critical_failure": "The Big Kraken sees you, and you see it. It gets up and leaves. You are left with the pickle and a feeling that you've been judged.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_exchange_student"}]},
                    "success": "The Big Kraken is huge, hot and a bit smug. The cook turns out to be Glorp's aunt and slips you extra onion rings, former rings of somewhere nice.",
                    "failure": "Your Big Kraken comes with the 'Sea Surprise' sauce, which Glorp once tried to warn you about. You spend the evening remembering.",
                }
            ],
        },
        {
            "label": "Try the Methane Shake",
            "description": "It's served at the temperature of Neptune. The cup has a warning on it. The warning is in a lot of languages.",
            "critical_success": "You drink it in one go, and nothing bad happens. The whole restaurant stands up and claps. They put your photo on the wall, next to the one of the Emperor of Triton.",
            "success": "The shake is so cold that it mixes up your thoughts. It tastes of blueberries and very large numbers. You leave a five-star review.",
            "mild_success": "You manage half the shake before your teeth give up. It's good, though. They give you a straw as a keepsake. The straw is cold.",
            "mild_failure": "Your tongue sticks to the straw. A very patient waiter helps you off with a hairdryer.",
            "failure": "The shake freezes you from the inside. A staff member thaws you out with a small star, and charges you for the star.",
            "critical_failure": "The shake is exactly as cold as the warning said. The warning was right. The staff apologise, and then the cup falls over and a manager says 'oh no' very gently.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Drank a Methane Shake on Neptune at its proper temperature",
        },
        {
            "label": "Ask for it your way",
            "description": "It's right there on the sign. No pickle, extra gravity, and could they make the bun a little more bun.",
            "critical_success": "The cook has never been asked for anything before and takes it as a calling. You get a burger made exactly as you asked, with a note of thanks pinned to the wrapper. It's art.",
            "success": "They get your order exactly right, apart from the gravity, which is 'a bit Neptune'. You're delighted.",
            "mild_success": "You get most of what you asked for. The bun is more bun. The pickle is still there, but it looks guilty about it.",
            "mild_failure": "Your order is read back to you in a language that has no word for 'no'. The pickle is in everything.",
            "failure": "The cashier says 'within the laws of physics' three times, very slowly. You get a plain burger and a leaflet about the laws of physics.",
            "critical_failure": "Your special request sets off an alarm. A very tall inspector takes your order away for study. You're given a free colouring book instead.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Take the kids' meal for the toy",
            "description": "The toy is a tiny working black hole. Collect all eight.",
            "critical_success": "The toy is the rare gold one, and it hums. The cashier whispers that you could sell it for a fortune. You keep it, because it's perfect.",
            "success": "You get a toy, a small burger and a paper crown. The toy is a little moon with a face. It says 'hello' in your voice.",
            "mild_success": "You get a toy and a small burger. The toy is the one everybody gets. It is, nevertheless, a small working moon.",
            "mild_failure": "The toy is sent back because it is unsafe. A man in a hat takes it back from you, very politely, and gives you a coupon.",
            "failure": "The toy is a tiny black hole, and you lose your house keys, a shoe and a sense of direction. The staff say that happens a lot.",
            "critical_failure": "The toy escapes and starts eating the napkin dispenser. The whole floor is evacuated. You pay for the dispenser and are banned from the kids' menu, which is a first.",
            "money_lost": {"critical_failure": -80},
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
    ],
}
