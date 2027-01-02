# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_lottery_ticket [money_madness/lottery_ticket.py]: hand_the_found_ticket_to_the_stranger on a win (in 2 to 8 days)
# May book:
#   then_money_lottery_ticket [money_madness/then_money_lottery_ticket.py]: ask_them_about_their_lucky_numbers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_lottery_ticket, when "hand_the_found_ticket_to_the_stranger" went well.

EVENT = {
    "id": "after_money_lottery_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_lottery_ticket",
        "option": "hand_the_found_ticket_to_the_stranger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pigeon Person",
    "description": "You handed a stranger that ticket off the pavement, and **they have not forgotten it**. Today they spot you outside the corner shop and wave with both arms. The pigeon is with them.",
    "options": [
        {
            "label": "Let them treat you to lunch",
            "description": "Never say no to a grateful person and a pie.",
            "critical_success": "Lunch lasts all afternoon, and they slip an envelope into your coat for luck.",
            "success": "A very good pie and excellent company.",
            "mild_success": "A good pie, shared with the pigeon.",
            "mild_failure": "They talk about lucky numbers until closing.",
            "failure": "They have forgotten their purse, so you pay.",
            "critical_failure": "The pigeon gets your lunch and then your hat.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Ask them about their lucky numbers",
            "description": "Purely out of scientific interest.",
            "critical_success": "Their method is nonsense, but you try it once on a scratchcard and you win.",
            "success": "You learn a great deal about sevens.",
            "mild_success": "You learn that the pigeon does the choosing.",
            "mild_failure": "You copy the numbers down and lose the paper.",
            "failure": "You buy a ticket on their advice and win nothing.",
            "critical_failure": "You bet far too much on the pigeon's favourites.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Say it was nothing",
            "description": "Smile, be modest and keep walking.",
            "critical_success": "Your modesty is too much for them. They tell the whole queue how lovely you are, and you feel happy for days.",
            "success": "They smile, you smile, and everyone carries on with their day.",
            "mild_success": "They insist it was something, three times.",
            "mild_failure": "They follow you to tell you it was something.",
            "failure": "They think you're brushing them off and look crushed.",
            "critical_failure": "They commission a poem about you and read it outside the shop.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
    ],
}
