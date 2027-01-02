# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_spare_ticket [friends/after_friend_spare_ticket.py]: judge_it_on_merit on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_spare_ticket, when "judge_it_on_merit" went badly.

EVENT = {
    "id": "then_friend_spare_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_spare_ticket",
        "option": "judge_it_on_merit",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Second Hearing",
    "description": "Your **decision about the last slice of cake** went badly. Someone wants it decided again. Your friends have set out two chairs, one new cake and a judge's wig made from a tea towel.",
    "options": [
        {
            "label": "Put on the judge's wig",
            "description": "Win back your good name.",
            "critical_success": "Your second ruling is so fine that they frame the tea towel and give you the first slice for ever.",
            "success": "A sensible decision. Both sides shake hands.",
            "mild_success": "A fair result, with only a little muttering.",
            "mild_failure": "The wig slips over your eyes and nobody takes you seriously any more.",
            "failure": "You say the opposite of what you said last time and they have it written down.",
            "critical_failure": "They overrule you, sentence you to wash up and eat the whole cake in front of you.",
            "effects": {"social": "+M", "intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Stop being the judge",
            "key": "retire_from_the_bench",
            "description": "Let them settle it.",
            "critical_success": "Left alone, they discover they both prefer biscuits, and toast your wisdom.",
            "success": "They work it out themselves. You're off duty.",
            "mild_success": "They manage it, loudly.",
            "mild_failure": "They won't let you quit in the middle.",
            "failure": "They toss a coin and it lands in the icing.",
            "critical_failure": "The cake is pulled in two directions and most of it reaches you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Bake more cake",
            "description": "Make the problem vanish.",
            "critical_success": "There's so much cake that the case is dropped and you're cheered as a peacemaker.",
            "success": "A slice each and plenty over.",
            "mild_success": "Yours is not as good, so now they fight over the good one.",
            "mild_failure": "It sinks in the middle. Nobody wants a slice with a hole.",
            "failure": "You use salt and unite them against you.",
            "critical_failure": "The oven smokes, the alarm sings and the court moves to the pavement.",
            "effects": {"social": "+S", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
    ],
}
