# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_ginger_tuft [hairdressers/ginger_tuft.py]: sweep_like_a_champion on mild success (next day)
# --- End of story links ---

# Sweeping Up Saturdays

EVENT = {
    "id": "hair_saturday_job",
    "stages": ["teen"],
    "title": "Sweeping Up Saturdays",
    "description": "Snips of Elm Road wants someone to sweep up hair and make tea on Saturdays. The broom is taller than you expected.",
    "options": [
        {
            "label": "Sweep like a champion",
            "description": "Not one hair left behind.",
            "critical_success": "The floor is so clean that a customer proposes a toast to it. You're given your own apron.",
            "success": "A very good day's sweeping, and a few coins in your pocket.",
            "mild_success": "You sweep well, but miss a ginger tuft that follows you home.",
            "mild_failure": "You sweep a customer's dropped hearing aid into the bag and spend an hour rummaging.",
            "failure": "You sweep so hard that hair goes into three cups of tea.",
            "critical_failure": "The hair bag bursts. The salon looks like it's been visited by a large, moulting bear.",
            "checks": {"fitness": 1},
            "effects": {"money": "+XS", "fitness": "+S"},
        },
        {
            "label": "Master the tea round",
            "description": "Six customers, six oddly specific orders.",
            "critical_success": "You remember every order, including the man who takes it 'pale but angry'. People will talk about it for years.",
            "success": "Every mug reaches the right person. The tips jar rattles.",
            "mild_success": "Mostly right. One sugarless customer has a lovely surprise.",
            "mild_failure": "You give the strong one to the lady with the nerves. She hasn't stopped talking.",
            "failure": "You trip over the dryer cable and soak a handbag.",
            "critical_failure": "The whole tray goes over the till. The till says 'ERROR' for the rest of the week.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "social": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Listen to the gossip",
            "description": "Sweep slowly near the chairs.",
            "critical_success": "You learn who took the church hall urn. This knowledge will serve you well.",
            "success": "You hear enough to be fascinating at home for days.",
            "mild_success": "You catch half a story and will never know the ending.",
            "mild_failure": "You're caught leaning on the broom with your mouth open.",
            "failure": "You repeat a story to the person it was about.",
            "critical_failure": "Your name becomes the gossip. You have to sweep around people discussing you.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
