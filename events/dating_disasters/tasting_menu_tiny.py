# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_tasting_menu_tiny [dating_disasters/after_date_tasting_menu_tiny.py]: admit_you_are_starving on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Tasting Menu

EVENT = {
    "id": "date_tasting_menu_tiny",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Tasting Menu",
    "description": (
        "Your date booked a very fashionable restaurant. There is no menu. "
        "There is a 'journey' of fourteen courses.\n\n"
        "The fourth course has arrived: a single pea on a slate, with a "
        "small cloud of smoke. The waiter has announced it as 'a memory of "
        "spring'. You are hungry enough to eat the slate."
    ),
    "options": [
        {
            "label": "Savour it with great seriousness",
            "description": "It is a memory of spring. Treat it as one.",
            "critical_success": "Your review of the pea is so moving that the chef comes out, weeps a little and gives you a second pea. Your date is awestruck.",
            "success": "You describe the pea as 'brave'. Your date nods slowly and says nobody has ever understood the pea so well.",
            "mild_success": "You chew the pea for a full minute. Your date copies you and you both nearly crack, but you hold it together.",
            "mild_failure": "You say the pea is 'nice'. The waiter looks hurt on the pea's behalf.",
            "failure": "You swallow the pea and the smoke and cough for a full minute. Other tables turn round to look.",
            "critical_failure": "You inhale the smoke, sneeze and fire the pea across the room. A man at the next table catches it and puts it in his pocket.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_auntie_new_diet"}]},
                    "success": "After an evening of Auntie Brenda's beige food, one pea with smoke on it is a riot of flavour. Your date says nobody has ever understood the pea so well.",
                    "mild_success": "You call the pea 'very brave, for a green'. Brenda would not have allowed it.",
                    "mild_failure": "You ask whether the pea counts as white or beige. Your date does not know what you mean, and neither does the waiter.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Admit you are starving",
            "conduct": "honest",
            "description": "Say it out loud. Somebody has to.",
            "critical_success": "Your date admits they are starving too. You sneak out together and share a bag of chips on the pavement, and it is the best meal either of you has had all year.",
            "success": "Your date bursts out laughing with relief. You split a burger from the van outside between courses.",
            "mild_success": "Your date says 'me too' in a whisper. You split a bread roll that you smuggle out of the basket.",
            "mild_failure": "Your date says that's not the point of the evening and the waiter overhears. The next course is a very small, very frosty carrot.",
            "failure": "Your date is offended that you do not appreciate the art. The sixth course is silence.",
            "critical_failure": "The waiter asks you to keep your hunger to yourself so as not to upset the other diners. Your date pretends not to know you.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Quietly eat the garnish too",
            "description": "It is food, technically. The flowers look edible.",
            "critical_success": "The garnish turns out to be the best bit. The waiter says you are the first guest to find the secret course, and brings you the real dessert early.",
            "success": "Nobody notices you eating the flowers. Your date notices and quietly eats theirs too, with a conspiratorial smile.",
            "mild_success": "The garnish is mostly bitter leaf. You smile through it and pretend that was the intention.",
            "mild_failure": "The garnish is a decorative twig. You chew for several minutes and your date watches.",
            "failure": "The garnish was a candle. Your mouth is waxy and your date asks if that was on purpose.",
            "critical_failure": "The garnish was inedible and the staff were meant to remove it. You are taken to the kitchen for a long chat with a very polite lady.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Go to the toilets and eat a cereal bar",
            "description": "You packed one for exactly this kind of evening.",
            "critical_success": "You come back refreshed, full of confidence and pea-based wit. Your date says you seem different and you say it is the memory of spring.",
            "success": "You return calm and content. The remaining ten courses seem less like punishment and more like jokes.",
            "mild_success": "The cereal bar helps, though the crumbs stay on your jumper for the rest of the evening.",
            "mild_failure": "You are gone so long that your date has eaten your fifth course. It was tiny, but still.",
            "failure": "The cereal bar wrapper is very loud. The whole bathroom hears you eating it, and so does the cloakroom.",
            "critical_failure": "A chef catches you in the corridor and gives you a long, wounded look. Your date later finds the wrapper on your seat.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "health": "+XS"},
        },
    ],
}
