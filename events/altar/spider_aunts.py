# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_wrath_spiders [altar/altar_wrath_spiders.py]: make_friends_with_them on a win (in 8 to 20 days)
# May book:
#   altar_spider_cardigan [altar/spider_cardigan.py]: name_every_one_of_them on a win (in 6 to 16 days)
# --- End of story links ---

# The six spiders named after aunts have news.

EVENT = {
    "id": "altar_spider_aunts",
    "title": "Auntie Has Had Babies",
    "description": "The spiders you named after your aunts have settled in nicely, stone necklaces and all. This morning the biggest one, Auntie Jean, leads you proudly to the airing cupboard. It is full. There are very many very small necklaces.",
    "faction": None,
    "once": True,
    "after": {
        "event": "altar_wrath_spiders",
        "option": "make_friends_with_them",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "options": [
        {
            "label": "Name every one of them",
            "description": "You're going to need more aunts.",
            "critical_success": "You name all two hundred without repeating. Grizelda, who respects that level of fussiness, sends a small and genuine blessing.",
            "success": "You manage most of them. The aunts are deeply touched.",
            "mild_success": "You give up at ninety and call the rest Susan.",
            "mild_failure": "You repeat a name. There's a scuffle.",
            "failure": "You run out at twelve and the others look hurt, all eight hundred eyes.",
            "critical_failure": "You call one by the wrong name and they all go silent at once.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "sets": {
                "rep": {
                    "goddess": "+1",
                },
            },
        },
        {
            "label": "Take them back to the altar",
            "description": "A family outing.",
            "critical_success": "Grizelda takes one look at the babies and goes completely soft. 'Look at their little necklaces.' You've never been so far up her list.",
            "success": "You deliver the lot in a picnic basket. She pretends to be annoyed, but not very well.",
            "mild_success": "Most of them go. Auntie Jean stays behind.",
            "mild_failure": "Half get out on the bus.",
            "failure": "She says they're your responsibility now and you carry them home again.",
            "critical_failure": "The basket breaks outside the post office.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "sets": {
                "rep": {
                    "goddess": "+3",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
        },
        {
            "label": "Find them good homes",
            "description": "A card in the newsagent's window.",
            "critical_success": "Every one has a new home by teatime. It turns out the street had a bad fly problem and lots of money.",
            "success": "They go to good homes for a fair price.",
            "mild_success": "A few find homes. The rest help you with the crossword.",
            "mild_failure": "Nobody replies but a man who only wants the necklaces.",
            "failure": "They all come back with friends.",
            "critical_failure": "Auntie Jean finds the advert and now refuses to talk to you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "+M",
                "social": "+S",
            },
        },
        {
            "label": "Shut the cupboard",
            "description": "You saw nothing.",
            "critical_success": "When you open it a week later they've grown up, tidied the towels and moved on, leaving a thank-you doily.",
            "success": "They're quiet in there. The towels have never been warmer.",
            "mild_success": "Small footsteps at night. You can live with it.",
            "mild_failure": "You need a towel. You don't get one.",
            "failure": "They let themselves out, through the keyhole, one at a time, all evening.",
            "critical_failure": "They web the cupboard, the landing and your bedroom door.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
