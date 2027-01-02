# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   meltdown_quit_in_style [meltdowns/quit_in_style.py]: quit_in_a_blaze_of_glory (in 4 to 12 days)
# --- End of story links ---

# After the meltdown that ended a job in style (meltdown_quit_in_style).

EVENT = {
    "id": "work_old_boss_calls",
    "title": "About That Wrong Shade of Blue",
    "description": "Your old boss is on the doorstep, holding two colour cards and looking tired.\n\n'Since you left,' they say, 'nobody knows which blue it is.'",
    "stages": [
        "young_adult",
        "adult",
    ],
    "once": True,
    "after": {
        "event": "meltdown_quit_in_style",
        "option": "quit_in_a_blaze_of_glory",
        "in_days": [
            4,
            12,
        ],
    },
    "options": [
        {
            "label": "Name your price for the right blue",
            "description": "Knowledge is money.",
            "critical_success": "You point. They gasp. The finance department pays a sum so large it needs its own colour card.",
            "success": "You point at the left one and take the cash.",
            "mild_success": "You're paid half, because you hesitated over the left one.",
            "mild_failure": "You point at the wrong one. They believe you, briefly.",
            "failure": "They remember how you left and decide to guess instead.",
            "critical_failure": "You point and say a word you used on your way out. They leave.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Make them a cup of tea and talk",
            "description": "Try not to be angry. Mostly.",
            "critical_success": "You talk for two hours. They apologise properly, and you both feel much lighter.",
            "success": "A decent chat. It's good to end it without anybody shouting.",
            "mild_success": "It's friendly, if you don't mention how you left. They mention how you left.",
            "mild_failure": "They came to talk about the blue and only the blue.",
            "failure": "The old argument starts up again halfway down the mug.",
            "critical_failure": "You mean to say sorry and instead resign all over again, from the start, waving your arms.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Pretend you're out",
            "description": "Behind the sofa you go.",
            "critical_success": "They leave a card and a very good cake. You eat it behind the sofa.",
            "success": "They give up after five minutes. Peace.",
            "mild_success": "They leave, but the swatches come through the letterbox.",
            "mild_failure": "Your phone rings while you're hiding. It's them.",
            "failure": "They can see your feet.",
            "critical_failure": "They look through the letterbox and you make eye contact. It lasts a long time.",
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
