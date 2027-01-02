# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_future_interview [time_travel/future_interview.py]: bluff_confidently on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_future_interview, when "bluff_confidently" went badly.

EVENT = {
    "id": "after_time_future_interview_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_future_interview",
        "option": "bluff_confidently",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Free Training From the Year 3000",
    "description": "Your bluff did not fool the interviewer from the year 3000, but the future has a scheme for people like you. A small cloud has delivered **a training course in Emotional Lawnmowing**.\n\nThere's an exam. The manual is crying.",
    "options": [
        {
            "label": "Study it properly",
            "description": "No more bluffing.",
            "critical_success": "You pass with distinction. The cloud pays a completion bonus and you feel you understand grass at last.",
            "success": "You pass. The manual stops crying.",
            "mild_success": "You only just pass, with a note about your tone.",
            "mild_failure": "You get as far as chapter two, 'Why the Blade Is Sad'.",
            "failure": "You fail, and the lawnmower takes it personally.",
            "critical_failure": "You upset the manual so badly that it floods the table.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Comfort the manual",
            "description": "It's clearly had a bad day.",
            "critical_success": "It cheers up so much that it gives you all the answers and a long hug between the pages.",
            "success": "It sniffs, smiles and falls open at the useful bits.",
            "mild_success": "It calms down, slightly damp.",
            "mild_failure": "It wants to talk about its childhood as a pamphlet.",
            "failure": "You say the wrong thing and it shuts for good.",
            "critical_failure": "You end up crying together all night.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Sell the course",
            "description": "Somebody will want the future.",
            "critical_success": "A man with a very long lawn pays you an astonishing amount, no questions asked.",
            "success": "You get a fair price for it.",
            "mild_success": "You're paid in a voucher.",
            "mild_failure": "The only buyer wants a refund by teatime.",
            "failure": "The cloud comes to collect, with a fee.",
            "critical_failure": "The future bills you for the course, the cloud and the manual's feelings.",
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+S"},
            "failure_effects": {"stress": 15},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
