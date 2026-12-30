# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_waiter_specials [dating_disasters/waiter_specials.py]: comfort_the_waiter on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_waiter_specials, when "comfort_the_waiter" went well.

EVENT = {
    "id": "after_date_waiter_specials",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_waiter_specials",
        "option": "comfort_the_waiter",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "The Waiter's Comeback",
    "description": "You were kind to the **heartbroken waiter**, and it did him good. An invitation arrives, written in careful verse. He is reading his new poems at the library, and you are in one of them.",
    "options": [
        {
            "label": "Sit in the front row",
            "description": "Take tissues.",
            "critical_success": "His poem about you gets a standing ovation, and a publisher buys you both supper.",
            "success": "It's sweet and only a little long. People come over to shake your hand.",
            "mild_success": "It's mostly about soup, but the last line is lovely.",
            "mild_failure": "It's forty minutes of closed doors.",
            "failure": "He cries, you cry, the librarian asks you both to cry more quietly.",
            "critical_failure": "You cough through the big line and he starts again from the top, every time.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Read a poem back",
            "description": "It seems only fair.",
            "critical_success": "Your four lines bring the house down. He frames them by the till and you eat free for a month.",
            "success": "Your poem is honest and short, and he hugs you.",
            "mild_success": "You rhyme 'friend' with 'friend', and he says that's brave.",
            "mild_failure": "You lose your place and read your shopping list.",
            "failure": "Your rhyme for 'spoon' causes a silence.",
            "critical_failure": "He takes your poem as criticism and writes a long reply about you, aloud.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send your apologies",
            "description": "A nice card and an early night.",
            "critical_success": "He writes a poem about your card, and it's the best thing he's done.",
            "success": "He's delighted with the card and pins it up.",
            "mild_success": "He replies with a brief, cheerful haiku.",
            "mild_failure": "The card arrives the day after.",
            "failure": "He reads your card aloud as a sad piece.",
            "critical_failure": "He turns up with the whole poetry circle to read to you at home.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
