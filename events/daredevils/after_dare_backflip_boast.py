# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_backflip_boast [daredevils/backflip_boast.py]: do_a_forward_roll_and_call_it_a_backflip on a loss (in 2 to 8 days)
# May book:
#   then_dare_backflip_boast [daredevils/then_dare_backflip_boast.py]: post_your_own_remix on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_backflip_boast, when "do_a_forward_roll_and_call_it_a_backflip" went badly.

EVENT = {
    "id": "after_dare_backflip_boast",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_backflip_boast",
        "option": "do_a_forward_roll_and_call_it_a_backflip",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Backflip: The Video",
    "description": "Your 'backflip', which was a forward roll with a **very bad landing**, was filmed. Somebody has set it to opera music, and it is going round town.",
    "options": [
        {
            "label": "Learn a real backflip",
            "description": "Show them all.",
            "critical_success": "After a week on crash mats you land a real one in front of the original crowd. Silence, then wild cheering.",
            "success": "You manage a proper flip, with someone ready to catch you. Your friend films that one too.",
            "mild_success": "You get halfway round, which is more than last time.",
            "mild_failure": "You mostly learn about crash mats, from very close up.",
            "failure": "You strain your neck and have to look sideways at people all week.",
            "critical_failure": "You land on the instructor. Somebody films that as well.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Post your own remix",
            "description": "Get there first.",
            "critical_success": "Your remix, with a choir and slow motion, is loved by everyone. You are famous in the best way.",
            "success": "People laugh with you now, which is a great improvement.",
            "mild_success": "Your remix gets a few likes and takes some heat out of it.",
            "mild_failure": "Your remix is less funny than the original. People say so.",
            "failure": "By mistake, you post the first video again, and write 'enjoy' under it.",
            "critical_failure": "Your remix brings the video to a whole new town. They have opinions too.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Keep your head down",
            "description": "People will forget about it.",
            "critical_success": "By Friday a goose has done something on the high street and nobody remembers you at all.",
            "success": "It fades. You enjoy a quiet week with your hood up.",
            "mild_success": "It mostly fades. One person still hums opera at you.",
            "mild_failure": "Every time you enter a room someone clears the furniture.",
            "failure": "A stranger asks you to do the flip. Then another.",
            "critical_failure": "The clip is shown on a big screen at the next party, on repeat.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
