# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   vamp_clocks_forward [vampire/clocks_forward.py]: knock_on_a_stranger_s_door on high success (in 4 to 12 days)
# --- End of story links ---

# The couple who sheltered you when the clocks went forward.

EVENT = {
    "id": "vamp_loft_couple",
    "forms": ["vampire"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "vamp_clocks_forward",
        "option": "knock_on_a_stranger_s_door",
        "outcome": "success",
        "in_days": [4, 12],
    },
    "title": "The Couple with the Loft",
    "description": "Priya and Sam, who let you sleep in their loft the morning the clocks went forward, have sent a card. 'Come to dinner! Seven o'clock, bring nothing.'\n\nThey still think you're a goth who'd been out too late. There is a drawing of garlic bread.",
    "options": [
        {
            "label": "Tell them the truth",
            "conduct": "honest",
            "description": "They did save your afterlife.",
            "critical_success": "They're thrilled. They've always wanted a friend who can get things down from high places, and the loft is yours whenever.",
            "success": "Sam says it explains a lot, Priya says it explains the bat, and dinner carries on.",
            "mild_success": "They think you're playing a goth joke and kindly play along.",
            "mild_failure": "They ask if you can prove it. You can't turn into a bat on a full stomach.",
            "failure": "Sam goes very quiet and moves the children's hamster.",
            "critical_failure": "Priya's cousin is in the Vampire Hunters' Guild, and is coming for pudding.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Stick with being a goth",
            "description": "Black coat, sad face, nothing to see.",
            "critical_success": "You are so convincing that Sam gives you all their old records. Several are worth a fortune, and you sell those.",
            "success": "A lovely evening of talking about music you pretend to like.",
            "mild_success": "You push the garlic bread round your plate and nobody notices.",
            "mild_failure": "Priya insists you try the garlic bread. Your lip swells like a plum.",
            "failure": "You blink at the candle and hiss. It's hard to take that back.",
            "critical_failure": "The hall mirror shows them the truth: you're not in it.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 350},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
        {
            "label": "Fix their loft as a thank-you",
            "description": "You've had a day to notice what's wrong up there.",
            "critical_success": "You find a tin of old coins under the boards, and they insist you take half.",
            "success": "A boarded, insulated, lightproof loft. They say it's yours in an emergency.",
            "mild_success": "You board half of it and put a foot through the other half.",
            "mild_failure": "You wake a nest of real bats, who are not pleased to meet a part-time one.",
            "failure": "You put your foot through their bedroom ceiling and pay for the plaster.",
            "critical_failure": "The floor gives way, you arrive at dinner from above and you pay for the ceiling.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "failure_effects": {"money": "-S", "stress": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": -170},
        },
    ],
}
