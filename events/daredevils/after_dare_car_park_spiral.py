# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_car_park_spiral [daredevils/car_park_spiral.py]: film_someone_else_doing_it on a win (in 2 to 8 days)
# May book:
#   then_dare_car_park_spiral [daredevils/then_dare_car_park_spiral.py]: make_a_proper_film on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_car_park_spiral, when "film_someone_else_doing_it" went well.

EVENT = {
    "id": "after_dare_car_park_spiral",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_car_park_spiral",
        "option": "film_someone_else_doing_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Director",
    "description": "You filmed somebody flying down the **car park spiral**, and you caught it. Now the rider wants a sequel, and has brought three friends who all want to be in it.",
    "options": [
        {
            "label": "Make a proper film",
            "description": "Storyboard and everything.",
            "critical_success": "Your six-minute epic gets a showing at the cinema next door, with popcorn. There is a standing ovation.",
            "success": "The film is slick and everyone in it loves you for it.",
            "mild_success": "It is a bit long, but the good bits are very good.",
            "mild_failure": "The riders argue about screen time until it gets dark.",
            "failure": "You film the whole thing with the lens cap on. You have some lovely audio.",
            "critical_failure": "A security guard puts a stop to the whole afternoon and walks you all out in a line.",
            "effects": {"happiness": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Charge them for filming",
            "description": "Directors cost money.",
            "critical_success": "They pay happily, and a skateboard company wants to hire you too.",
            "success": "They all put money in and pay. You are a professional now.",
            "mild_success": "They pay part in coins and part in crisps.",
            "mild_failure": "They say their mate will do it free, and their mate does.",
            "failure": "You spend longer arguing about money than filming.",
            "critical_failure": "You drop your phone while counting coins and the screen cracks.",
            "effects": {"money": "+M"},
            "failure_effects": {"social": "-S"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ride in this one yourself",
            "description": "Step in front of the camera.",
            "critical_success": "You ride the spiral like you were born on it, and the rider films it beautifully. Glorious.",
            "success": "A wobbly, joyful run, caught on film for ever.",
            "mild_success": "You manage two floors and a very good facial expression.",
            "mild_failure": "You fall off at the first bend and the rider keeps filming.",
            "failure": "You scrape both knees and the video is mostly you shouting 'ow'.",
            "critical_failure": "You roll into the barrier, which comes down on your foot just as the camera zooms in.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
    ],
}
