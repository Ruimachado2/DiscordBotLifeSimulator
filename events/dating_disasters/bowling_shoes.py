# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_bowling_shoes [dating_disasters/after_date_bowling_shoes.py]: ask_to_swap_for_a_smaller_pair on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Bowling Shoes

EVENT = {
    "id": "date_bowling_shoes",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Bowling Shoes",
    "description": (
        "Your date suggested bowling, which sounded charming. Then the "
        "counter lad handed you a pair of rental shoes in size eleven, "
        "bright orange, still warm from the last customer.\n\n"
        "You are a size seven. Your date is already lacing up and smiling."
    ),
    "options": [
        {
            "label": "Wear them anyway",
            "description": "Shuffle like a penguin and call it style.",
            "critical_success": "You shuffle into a perfect strike by pure accident and your date cheers so loudly the whole alley joins in. They ask for your number on the scoreboard. You start dating.",
            "success": "Your penguin walk becomes the highlight of the evening. Your date laughs until they hiccup and asks you out again. You start dating.",
            "mild_success": "You flap down the lane and score eleven. Your date says it was the most entertaining eleven they have ever seen. You start dating.",
            "mild_failure": "You lose a shoe halfway down the lane. It knocks over two pins, which is your best result of the night.",
            "failure": "You trip over the toe of your own shoe and slide gently into the gutter with the ball. Your date films none of it, which is almost worse.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You slide the full length of the lane and take out the pins yourself. A man in a polo shirt announces it as a foul over the speakers.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Bowl in your socks",
            "description": "Rules are for people with matching feet.",
            "critical_success": "Your socks have tiny llamas on them and your date adores it. They get a pair of their own from the vending machine and you bowl as a set. You start dating.",
            "success": "The staff let it slide and your date admires your confidence. You get chatting over chips and agree to meet again. You start dating.",
            "mild_success": "A teenager in a polo shirt tells you off, but your date finds your rebellion sweet. You start dating.",
            "mild_failure": "Your socks have a hole in the toe. Your date politely looks at the ceiling for forty minutes.",
            "failure": "You are asked to leave the lane for safety reasons. You wait by the vending machine and eat a sad packet of crisps.",
            "critical_failure": "You are banned for life from the alley after a lengthy conversation about floors. Your date is mortified and takes a taxi home.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "date_crazy_golf_fury"}]},
                    "success": "'At least you're not the crazy golf one,' your date says, having heard about that. Compared with that, socks are nothing. You get chatting over chips and agree to meet again.",
                    "mild_success": "You mention the last person you played crazy golf with. Your date agrees to see you again, if only for your safety.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "sets": {"partner": "dating"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Ask to swap for a smaller pair",
            "description": "Boring, sensible, correct.",
            "critical_success": "The lad finds a pair of size sevens in a hidden drawer, and a free bucket of chips for being polite. Your date is quietly impressed by your manners.",
            "success": "You get a pair that fits. Your date agrees you look much more competent, which is a very specific compliment.",
            "mild_success": "You get shoes that fit, though one is blue and one is red. Nobody says anything.",
            "mild_failure": "There are no size sevens. You get a size eight with a lot of tissue paper in the toes.",
            "failure": "The only size seven is a child's shoe with a cartoon dinosaur on it. Your date takes a photo.",
            "critical_failure": "The lad laughs and says everyone gets size eleven on date night. The whole queue turns to look at your feet.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Suggest the arcade instead",
            "description": "Nobody has ever been shoe-checked at an arcade.",
            "critical_success": "You win a giant plush banana on the claw machine and give it to your date. They carry it home like a trophy and text you good night with a banana emoji. You start dating.",
            "success": "You beat your date at air hockey twice. They demand a rematch next week, which counts as a date. You start dating.",
            "mild_success": "The arcade is loud and sticky and nobody can hear a thing. You both pretend that was the plan, and end up holding hands by the exit. You start dating.",
            "mild_failure": "Your date is quietly furious about the bowling and plays pinball in a sulk.",
            "failure": "The claw machine eats a pocketful of coins and your date's patience too.",
            "critical_failure": "You lose every token in ten minutes. Your date uses theirs to win a plastic ring and gives it to a stranger instead.",
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-XS"},
            "sets": {"partner": "dating"},
        },
    ],
}
