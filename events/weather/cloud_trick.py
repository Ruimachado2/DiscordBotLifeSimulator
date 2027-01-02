# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_own_cloud [weather/own_cloud.py]: befriend on a win (in 2 days)
# --- End of story links ---

# The Cloud Has Learned a Trick

EVENT = {
    "id": "wx_cloud_trick",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cloud Has Learned a Trick",
    "description": "Your cloud is back, and it has been practising. It can now do snow, a small rainbow and one tiny clap of thunder, and it would very much like an audience.",
    "after": {
        "event": "wx_own_cloud",
        "option": "befriend",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Book it a show",
            "description": "Tickets at the door.",
            "critical_success": "The church hall sells out. The cloud takes a bow and you take the takings.",
            "success": "A lovely afternoon show. Enough money in the tin to make it worthwhile.",
            "mild_success": "It does the rainbow and forgets the rest.",
            "mild_failure": "Stage fright. It drizzles on the front row.",
            "failure": "It does the thunder indoors, repeatedly. You refund everyone.",
            "critical_failure": "A blizzard in the church hall. You have to pay for the damage to the piano.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
            "money_gained": {
                "success": "+S",
                "critical_success": "+L",
            },
            "money_lost": {"failure": "-S", "critical_failure": -200},
        },
        {
            "label": "Water the allotments",
            "description": "Give it a real job.",
            "critical_success": "The marrows grow to the size of canoes. The allotment society makes you both honorary members.",
            "success": "Everything perks up, and there's a bag of runner beans for your trouble.",
            "mild_success": "It waters the beans and floods the shed a little.",
            "mild_failure": "It waters only one gooseberry bush, with great love.",
            "failure": "It snows on the seedlings.",
            "critical_failure": "It hails on the prize marrow. Its grower will never forgive either of you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "health": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Just applaud",
            "description": "It only wants to be noticed.",
            "critical_success": "Touched, it performs a double rainbow for you alone. You feel you could do anything.",
            "success": "It glows, pink and pleased.",
            "mild_success": "It insists on an encore, then another.",
            "mild_failure": "It can tell you're not really watching.",
            "failure": "You clap at the wrong moment and it sulks on your head.",
            "critical_failure": "It bows so low it falls down your collar.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "critical_success_sets": {
                "flags": ["mood_inspired"],
            },
        },
    ],
}
