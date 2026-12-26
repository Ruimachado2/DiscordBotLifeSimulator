# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_magician [dating_disasters/magician_date.py]: do_a_trick_back on a win (in 5 to 14 days)
# --- End of story links ---

# Follows out-tricking a magician on a date.

EVENT = {
    "id": "date_marvello_double_act",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Double Act",
    "description": "The Astounding Marvello has booked your first proper show together: the back room of a pub, a box of saws and a dove with a bad attitude.\n\nIt all started with that coin behind their ear. 'Tonight,' says Marvello, from inside a cape, 'you're the one doing the sawing.'",
    "after": {
        "event": "date_magician",
        "option": "do_a_trick_back",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "options": [
        {
            "label": "Saw Marvello in half",
            "description": "Carefully.",
            "critical_success": "Both halves take a bow. A man from the telly is in the audience and leaves his card.",
            "success": "A clean cut and a clean join. The pub goes wild.",
            "mild_success": "The halves go back together very slightly out of line. Marvello finds it refreshing.",
            "mild_failure": "The saw sticks. You finish the act with Marvello shouting advice from the box.",
            "failure": "You saw the table. Only the table. It was the landlord's favourite.",
            "critical_failure": "The halves wander off separately and it takes until closing time to round them up.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Do the coin trick again",
            "description": "Stick to what you know.",
            "critical_success": "The coin trick brings the house down and someone throws a tenner, which you also make vanish, into your pocket.",
            "success": "The old trick still works, and Marvello still gasps.",
            "mild_success": "It works on the second go. Nobody minds.",
            "mild_failure": "You drop the coin. A dog eats it.",
            "failure": "The coin is stuck behind the landlord's ear and he wants it out now.",
            "critical_failure": "Coins pour from your ear and will not stop. It is less profitable than it sounds: they are buttons.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Stay home and practise nothing",
            "description": "Call in sick with a sore wand.",
            "critical_success": "Marvello cancels too, and you have the loveliest quiet evening with no doves in it at all.",
            "success": "Marvello goes solo and comes home glowing with a bag of chips for you.",
            "mild_success": "Marvello is a bit put out, but keeps the chips warm.",
            "mild_failure": "The dove stays behind with you and it holds a grudge.",
            "failure": "Marvello performs your half with a cardboard cut-out and says it was better.",
            "critical_failure": "Marvello makes your house keys disappear and takes a week to bring them back.",
            "effects": {"stress": "-M"},
        },
    ],
}
