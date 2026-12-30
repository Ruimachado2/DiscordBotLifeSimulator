# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_spare_ticket [friends/spare_ticket.py]: draw_straws on a win (in 2 to 8 days)
# May book:
#   then_friend_spare_ticket [friends/then_friend_spare_ticket.py]: judge_it_on_merit on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_spare_ticket, when "draw_straws" went well.

EVENT = {
    "id": "after_friend_spare_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_spare_ticket",
        "option": "draw_straws",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Keeper of the Straws",
    "description": "Your straw draw for the spare gig ticket went so smoothly that your friends now bring you every dispute. Today two of them want you to settle **who gets the last slice of a very good cake**.",
    "options": [
        {
            "label": "Draw straws again",
            "description": "The old ways are best.",
            "critical_success": "The winner is so touched by the fairness that they cut the slice in three.",
            "success": "A clean draw and a gracious loser. You are a legend of justice.",
            "mild_success": "It works, though the loser wants to inspect the straws.",
            "mild_failure": "You've run out of straws and use spaghetti, which snaps. It's all very unclear.",
            "failure": "Both pull a short one. Nobody can explain it.",
            "critical_failure": "While they argue over the straws, the cake slides off the plate on to the floor.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Judge it on merit",
            "description": "Hear both cases.",
            "critical_success": "Your ruling is so wise that both of them thank you and buy you a whole cake.",
            "success": "Both accept your verdict. It's a proud moment.",
            "mild_success": "One accepts it cheerfully and the other accepts it eventually.",
            "mild_failure": "Each case is so moving that you can't choose, and the cake goes stale.",
            "failure": "The loser says you were always biased, and lists dates.",
            "critical_failure": "Both turn on you, and leave together, with the cake, best of friends.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Eat the slice yourself",
            "description": "The judge's fee.",
            "critical_success": "It is the finest slice of your life and they admit they'd have done the same.",
            "success": "You eat it calmly. The argument is over, which was the job.",
            "mild_success": "You get most of it down before they grab the plate.",
            "mild_failure": "They watch every mouthful in silence.",
            "failure": "It turns out to be a display slice and tastes of furniture polish.",
            "critical_failure": "They never bring you another dispute, or another cake.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "conduct": "selfish",
        },
    ],
}
