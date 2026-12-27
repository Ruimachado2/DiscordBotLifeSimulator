# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rel_croissant_anniversary [relationships/croissant_anniversary.py]: any option except let_them_have_it on a win (in 3 to 6 days), if its conditions hold
# --- End of story links ---

# Love in Aisle Five

EVENT = {
    "id": "rel_love_in_aisle_five",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "weight": 1.5,
    "title": "Love in Aisle Five",
    "description": (
        "There is one croissant left in the supermarket bakery. You and a "
        "stranger reach for it at exactly the same moment.\n\n"
        "Your hands touch. The tongs clatter to the floor. Somewhere, a "
        "violin starts playing. (It's the store's radio, but still.)"
    ),
    "options": [
        {
            "label": "Offer to share it",
            "conduct": "kind",
            "description": "Half each. Very mature.",
            "critical_success": "You split the croissant perfectly in half, as if by fate. Three hours on a bench, a date on Friday, and the bakery now calls you 'the couple'.",
            "success": "You split the croissant on a bench outside and talk for three hours. You have a date on Friday.",
            "mild_success": "You talk for an hour and get a date on Friday, though they spend most of the hour describing their ex's opinions on pastry.",
            "mild_failure": "You tear it unevenly, apologise twice, and they leave politely with the crumbs and no phone number. Still, a nice croissant.",
            "failure": "You tear it unevenly. They get the big half and a small, permanent grudge forms. You never see them again.",
            "critical_failure": "You squeeze too hard and the croissant explodes over both of you. A shop assistant arrives with a mop and a look. You never see them again.",
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "success": "You split the croissant on a bench and talk for three hours without once thinking about {ex}. You have a date on Friday.",
                    "failure": "You tear it unevenly. As they leave, you spot {ex} at the till, watching the whole thing with enormous interest.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"partner": "dating", "flags": ["mood_in_love"]},
        },
        {
            "label": "Challenge them to a duel",
            "description": "Baguettes at dawn. Well, at 4pm.",
            "critical_success": "Your duel is so magnificent the bakery staff applaud and hand out free cake. The stranger asks you out before the crumbs have settled.",
            "success": "The duel is so dramatic a crowd gathers. You lose, they insist on buying you dinner, and that's how it starts.",
            "mild_success": "Both baguettes snap on the first swing. It's not dramatic, but they laugh, and you get a date out of it, plus a bill for two baguettes.",
            "mild_failure": "The duel ends in a draw and a fine for damaged bread. The stranger shakes your hand firmly and leaves forever.",
            "failure": "Security escorts you both out. The croissant is confiscated. Nobody wins.",
            "critical_failure": "You trip on the dropped tongs mid-lunge and take down the whole bread aisle. You are banned from the supermarket, and possibly from bread.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "money_lost": {"mild_failure": "-XS", "mild_success": "-XS"},
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
            "sets": {"partner": "dating", "flags": ["mood_in_love"]},
        },
        {
            "label": "Write a poem on the receipt",
            "description": "Roses are red, croissants are flaky...",
            "critical_success": "Your poem is so good they read it aloud to the whole queue. Someone cries. They write their number under it, with 'Friday?'.",
            "success": "They read it, laugh, and write their number underneath. It rhymes.",
            "mild_success": "They like the poem, but correct your spelling of 'croissant' before writing down their number. A date is a date.",
            "mild_failure": "The receipt is too short. Your poem ends at 'roses are red'. They give you a polite smile and leave with the croissant.",
            "failure": "The receipt printer runs out of ink halfway through. They receive the words 'my heart is a' and a phone number for a carpet shop.",
            "critical_failure": "You hand them the receipt for your corn plasters by mistake. They read it, nod slowly, and back away into the frozen section.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "sets": {"partner": "dating", "flags": ["mood_in_love"]},
        },
        {
            "label": "Let them have it",
            "description": "Walk away with your dignity and no croissant.",
            "critical_success": "They chase you to the car park with the whole croissant and the name of the best bakery in town. You think about them for a month.",
            "success": "They call after you and give you half anyway. You don't swap numbers, but you think about it for weeks.",
            "mild_success": "They offer you a corner of it. It's mostly the flaky bit that goes everywhere, but the thought is lovely.",
            "mild_failure": "They thank you and leave. The muffin you buy instead is fine. Just fine.",
            "failure": "They eat it while making eye contact. You buy a sad muffin instead.",
            "critical_failure": "They take the croissant and, on reflection, your trolley. You go home with nothing but a cucumber that wasn't yours.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "'You can have it,' you say. 'I bake better ones.' They want proof. You don't swap numbers, but you do swap an address for Saturday, and then you lose it.",
                    "failure": "They eat it while you explain, as a master baker, everything that's wrong with it. They leave halfway through lamination.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_lost": {"critical_failure": "-S", "failure": "-XS", "mild_failure": "-XS"},
        },
    ],
}
