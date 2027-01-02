# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_borrow_chaise [amateur_dramatics/borrow_chaise.py]: borrow_one_from_a_stranger on a win (in 4 days)
# --- End of story links ---

# The Chaise Must Go Home

EVENT = {
    "id": "play_chaise_return",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Chaise Must Go Home",
    "description": "The run is over and the borrowed chaise is due back. It has acquired a wine stain, a false moustache and a dent shaped exactly like Gerry.",
    "after": {
        "event": "play_borrow_chaise",
        "option": "borrow_one_from_a_stranger",
        "outcome": "win",
        "in_days": 4,
    },
    "options": [
        {
            "label": "Tell the truth",
            "key": "come_clean",
            "conduct": "honest",
            "description": "Show them the stain.",
            "critical_success": "The owner says the stain makes it the best it's ever looked, and donates it to the society.",
            "success": "They laugh it off and book seats for the next show.",
            "mild_success": "They accept it, but they look cross.",
            "mild_failure": "They'd like it to have a new cover, and wait until you agree.",
            "failure": "It's a family heirloom and the family would like money.",
            "critical_failure": "It was Great-Aunt Vera's. The whole family arrives, in black, with an invoice.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "stress": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Turn the cushion over",
            "description": "What stain?",
            "critical_success": "The other side turns out to be in mint condition, with money stuffed down the back that they insist you keep.",
            "success": "They never notice. You sleep like a baby.",
            "mild_success": "They don't notice today.",
            "mild_failure": "The other side is worse.",
            "failure": "The moustache falls out as they sit down.",
            "critical_failure": "They turn it back over in front of you, very slowly, and you're charged for the lot.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Leave it on the drive",
            "description": "Ring the bell and run.",
            "critical_success": "You're a blur. They find it, assume it's always been that way, and send a thank-you card.",
            "success": "Delivered without a single awkward word.",
            "mild_success": "You get away, but they know where you live.",
            "mild_failure": "It rains.",
            "failure": "You're chased down the drive in slippers.",
            "critical_failure": "A goose family moves onto it immediately. The owner holds you responsible for the geese.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
            },
            "failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
        },
    ],
}
