# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   small_last_pineapple [inconveniences/last_pineapple.py]: any option except let_her_have_it_and_buy_a_melon (in 8 to 20 days)
# --- End of story links ---

# The pineapple lady comes back.

EVENT = {
    "id": "small_supermarket_lady",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "after": [
        {
            "event": "small_last_pineapple",
            "option": "duel",
            "in_days": [
                8,
                20,
            ],
        },
        {
            "event": "small_last_pineapple",
            "option": "distract",
            "in_days": [
                8,
                20,
            ],
        },
    ],
    "title": "Her Again",
    "description": "You're in the post office queue. The person in front turns round slowly. Tartan trolley. Walking stick. 'Pineapple,' she says.",
    "options": [
        {
            "label": "Apologise properly",
            "description": "With feeling.",
            "critical_failure": "She makes you say it again, louder, for the whole queue.",
            "failure": "She doesn't accept it. She takes your place in the queue instead.",
            "mild_failure": "She says she'll think about it, and stares at you while she thinks, for twenty minutes.",
            "mild_success": "A stiff nod. The war is paused.",
            "success": "Apology accepted. She shows you photos of her pineapple upside-down cake.",
            "critical_success": "She forgives you and gives you the recipe nobody has ever been given.",
            "effects": {
                "stress": "-M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Cut in front of her",
            "description": "Finish what you started.",
            "critical_failure": "The whole queue turns on you. You're walked out by a man with a parcel.",
            "failure": "The walking stick comes down like a barrier at a railway crossing.",
            "mild_failure": "You gain one place and lose all respect.",
            "mild_success": "You get to the counter first, to find it's closing.",
            "success": "Served first. She shakes her fist magnificently.",
            "critical_success": "She bows. At last, someone as tough as her.",
            "effects": {
                "happiness": "+M",
                "stress": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Pretend you've never met",
            "description": "Who, me?",
            "critical_failure": "She has a drawing of you. She passes it round.",
            "failure": "'Pineapple,' she says again, and again, until you leave.",
            "mild_failure": "She isn't fooled, but she is tired.",
            "mild_success": "She squints, shrugs and turns back.",
            "success": "She decides it was someone better looking.",
            "critical_success": "You're so convincing that she apologises to you.",
            "effects": {
                "happiness": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
