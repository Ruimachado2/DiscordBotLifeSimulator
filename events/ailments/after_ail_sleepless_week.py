# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_sleepless_week [ailments/sleepless_week.py]: sleep_in_the_shed on a loss (in 2 to 8 days)
# May book:
#   then_ail_sleepless_week [ailments/then_ail_sleepless_week.py]: get_up_a_street_petition on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ail_sleepless_week, when "sleep_in_the_shed" went badly.

EVENT = {
    "id": "after_ail_sleepless_week",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_sleepless_week",
        "option": "sleep_in_the_shed",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Shed Has Not Worked",
    "description": "You **tried sleeping in the shed** to escape the car alarm, and the night went badly. The alarm is still at it, every nine minutes, and you're starting to hum along.",
    "options": [
        {
            "label": "Learn its tune",
            "description": "If you can't beat it, sing it",
            "critical_success": "You harmonise so beautifully that the alarm stops, apparently embarrassed. You sleep for a whole day.",
            "success": "By bedtime it's a lullaby, and off you drift.",
            "mild_success": "You doze on the slow bits.",
            "mild_failure": "You can't stop humming it, even at the shops.",
            "failure": "You do the whoop-whoop part out loud at a very quiet moment.",
            "critical_failure": "You learn it so well that you carry on after it stops.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
        {
            "label": "Get up a street petition",
            "description": "Signed by everyone with bags under their eyes",
            "critical_success": "The whole road signs in pyjamas and the alarm is fixed by lunch. You're carried home, asleep.",
            "success": "The owner sees the names and has it seen to at once.",
            "mild_success": "Plenty of people sign, and the alarm is moved a little further off.",
            "mild_failure": "Everyone signs the wrong page and you have a petition about bins.",
            "failure": "The neighbours are too tired to be nice about it.",
            "critical_failure": "You knock on the owner's door by mistake and ask them to sign it. They refuse, loudly.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Sleep at the launderette",
            "description": "Warm, humming and open late",
            "critical_success": "Nothing on earth is as soothing as a tumble dryer. You wake folded and refreshed.",
            "success": "You get a solid nap on the bench, smelling of clean towels.",
            "mild_success": "You nap, and wake up with a stranger's sock on your knee.",
            "mild_failure": "The bench is hard and the lights are very bright.",
            "failure": "You're woken every few minutes to ask if that's your wash.",
            "critical_failure": "You nod off against a damp heap and wake with a streaming cold.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
    ],
}
