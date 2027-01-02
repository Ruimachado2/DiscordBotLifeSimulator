# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   activity_night_out [activities/night_out.py]: a_big_night_out on a loss (next day)
# --- End of story links ---

# The Morning After
# Follows a night out from /activity that went wrong.

EVENT = {
    "id": "night_out_morning_after",
    "followup_only": True,
    "title": "The Morning After",
    "description": (
        "You wake up with a traffic cone on your bedroom floor, a stamp on "
        'your hand that says "VIP" and sixty-four unread messages.\n\n'
        'Your phone has a new contact called "DO NOT CALL".'
    ),
    "sets": {"flags": ["mood_hungover"]},
    "options": [
        {
            "label": "Piece the night together",
            "description": "Photos, receipts and a lot of detective work.",
            "critical_success": "You work it all out: you won a karaoke contest, returned a lost dog and were made a VIP (very important person) for it. You come out of this a local hero, and half the town now wants to be your friend.",
            "success": "The photos tell the story: some dancing, some singing, nothing terrible. You return the traffic cone and feel at peace.",
            "mild_success": "You work most of it out. The cone remains a mystery, but you decide it's yours now. You name it Colin.",
            "mild_failure": "The more you find out, the worse it gets. You stop at the photo of you in a borrowed wig and decide not to know.",
            "failure": "You find a receipt for forty portions of chips. You have no chips. You will never know where the chips went.",
            "critical_failure": 'You call "DO NOT CALL". It\'s your boss. You were very honest with them last night, it turns out.',
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": 'You call "DO NOT CALL". It\'s the woman from the chip shop. You were very honest with her last night, it turns out.',
                }
            ],
            "checks": {"intelligence": 1},
            "critical_success_effects": {"social": 35},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Apologise to everyone",
            "conduct": "honest",
            "description": "One message to the whole group. Just in case.",
            "critical_success": "Everyone says you were the best part of the night and there's nothing to apologise for. Your friends love you more than ever.",
            "success": "Your friends laugh it off and send you the funniest photos. All is forgiven, and you have new nicknames.",
            "mild_success": "Most people forgive you. One friend wants their hat back. You don't have their hat.",
            "mild_failure": "You apologise to the group chat and accidentally to your dentist. They have questions.",
            "failure": "It turns out you have a lot to apologise for. It takes all day. The list keeps growing.",
            "critical_failure": "Your apology is so long and so detailed that people who weren't there now know everything. It's being read aloud at work.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Your apology is so long and so detailed that people who weren't there now know everything. It's being read aloud at the bus stop.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Stay in bed all day",
            "description": "The curtains stay shut. The world can wait.",
            "critical_success": "You sleep for fourteen hours and wake up feeling like a brand-new person. The messages sort themselves out without you.",
            "success": "A long, lovely lie-in. By evening you feel human again and the cone looks almost decorative.",
            "mild_success": "You sleep most of the day, waking only to eat toast in bed. Crumbs everywhere, but you feel better.",
            "mild_failure": "You try to sleep, but the phone buzzes every ten minutes. You give up and lie there feeling guilty.",
            "failure": "You stay in bed so long you miss a friend's birthday. They put it in the group chat. With a sad face.",
            "critical_failure": "You stay in bed so long that a neighbour reports you missing. The police knock. You answer in a dressing gown, holding the cone.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
