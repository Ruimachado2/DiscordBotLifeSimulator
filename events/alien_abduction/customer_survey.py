# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_neptune_burger [alien_abduction/neptune_burger.py]: ask_what_the_prize_draw_is on high success (in 2 to 4 days)
#   war_arrival [street_war/war_arrival.py]: give_earth_a_glowing_review on extreme failure (next day), if its conditions hold
# --- End of story links ---

# Your Abduction Experience Matters to Us

EVENT = {
    "id": "alien_customer_survey",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.3,
    "title": "Your Abduction Experience Matters to Us",
    "description": 'You\'re beamed up in the middle of a supermarket car park. No probes, no tests. A small grey alien with a clipboard just smiles at you.\n\n"Thank you for being abducted today. On a scale of one to ten, how likely are you to recommend Earth to a friend?"',
    "options": [
        {
            "label": "Give Earth a glowing review",
            "description": "Ten out of ten. Lovely planet.",
            "critical_success": "They're so delighted they upgrade Earth to 'Premium' and drop you home with a hamper of space cheese and a gold loyalty card.",
            "success": "They thank you warmly and beam you back right where you were, with your shopping still cold and a loyalty card in your pocket.",
            "mild_success": "They thank you, but put you back in the wrong car park. You walk home with frozen peas melting and a loyalty card stuck to them.",
            "mild_failure": "They think you're lying and ask 47 follow-up questions.",
            "failure": "They ask for examples. You can't think of any. It's very awkward.",
            "critical_failure": "They believe you completely and decide to move here. All of them. Into your street.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"flags": ["item_alien_loyalty_card"]},
        },
        {
            "label": "Give Earth one star",
            "conduct": "honest",
            "description": "Be honest. The trains, for a start.",
            "critical_success": "They take your feedback seriously and fix the trains. Everyone in the country is happier and nobody knows why.",
            "success": "They nod, write everything down, and give you a voucher for a free abduction.",
            "mild_success": "They thank you for the feedback and put a small, sad sticker on your forehead.",
            "mild_failure": "They're offended on Earth's behalf and drop you off on a roundabout.",
            "failure": "They ask you to leave the spaceship. Immediately. You're quite high up.",
            "critical_failure": "They agree Earth is one star and decide to rate you too. You're asked to leave the spaceship mid-flight.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Rated the abduction one star and was asked to leave the spaceship mid-flight",
        },
        {
            "label": "Ask what the prize draw is",
            "description": "Surveys always have a prize draw.",
            "critical_success": "You win the prize draw: a small moon, named after you. It shows up on star charts and everything.",
            "success": "You win a voucher for a free meal on Neptune. They throw in a lift home.",
            "mild_success": "You win a keyring. It's a very nice keyring. It's slightly radioactive.",
            "mild_failure": "You're entered into the draw. The draw is in 4,000 years.",
            "failure": "The prize is being studied for a week. You did ask.",
            "critical_failure": "You win first prize: a lifetime of surveys. They visit every Thursday.",
            "checks": {"happiness": 1},
            "effects": {"money": "+M", "happiness": "+S"},
        },
        {
            "label": "Ask to speak to the manager",
            "description": "This was not on your shopping list.",
            "critical_success": "The manager is mortified, refunds your whole day and gives you a full set of space crockery.",
            "success": "The manager apologises and sends you home with your shopping, plus a free trolley.",
            "mild_success": "The manager arrives, and is also a small grey alien with a clipboard. He asks you the same question.",
            "mild_failure": "The manager puts you on hold. The hold music lasts three hours and is entirely whale noises.",
            "failure": "The manager files a complaint about you and bans you from all future abductions. You're weirdly hurt.",
            "critical_failure": "The manager sees you, screams, and has you flown back to Earth by the slowest possible route.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
    ],
}
