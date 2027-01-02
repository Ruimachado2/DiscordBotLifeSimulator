# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_negotiating_alarm_clock [inventions/negotiating_alarm_clock.py]: offer_it_a_better_deal_in_writing on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows invent_negotiating_alarm_clock, when "offer_it_a_better_deal_in_writing" went badly.

EVENT = {
    "id": "after_invent_negotiating_alarm_clock_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_negotiating_alarm_clock",
        "option": "offer_it_a_better_deal_in_writing",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Let the Toaster Decide",
    "description": "Your **written offer** to the alarm clock did not go your way. It now says someone else must decide who is right, and it has chosen the toaster.",
    "options": [
        {
            "label": "Accept the toaster",
            "description": "It seems friendly",
            "critical_success": "The toaster rules entirely for you, and throws in a celebratory crumpet.",
            "success": "A fair settlement: seven-fifteen, no biscuit, everyone signs.",
            "mild_success": "Seven-fifteen and half a biscuit. You can live with it.",
            "mild_failure": "The toaster takes a bribe of crumbs.",
            "failure": "The toaster is offended by your tone and sides with the clock.",
            "critical_failure": "The two of them form a partnership. Breakfast now has terms too.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Fight it line by line",
            "description": "Bring your reading glasses",
            "critical_success": "You find a loophole so fine that the clock concedes everything and rings humbly from then on.",
            "success": "Your argument is tight. The clock grumbles and agrees.",
            "mild_success": "You win the point about snoozing and lose the one about weekends.",
            "mild_failure": "You argue until well past the time you wanted to get up.",
            "failure": "The clock cites your own contract against you.",
            "critical_failure": "You lose so thoroughly that you now owe it a fortnight of biscuits.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Buy a plain clock",
            "description": "One that only rings",
            "critical_success": "The new clock just rings, sweetly, on time. The old clock is so shaken that it says sorry and behaves.",
            "success": "The plain clock does its one job. Mornings are simple again.",
            "mild_success": "The plain clock works, while the other sulks loudly in a drawer.",
            "mild_failure": "The plain clock runs slow.",
            "failure": "The old clock talks to the plain clock and now it wants things too.",
            "critical_failure": "Both clocks go off at four, in harmony, with demands.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
    ],
}
