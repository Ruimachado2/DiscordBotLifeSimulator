# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_cat_deepfake [internet_fame/cat_deepfake.py]: report_it_and_move_on on a loss (in 2 to 8 days)
# May book:
#   then_net_cat_deepfake [internet_fame/then_net_cat_deepfake.py]: sign_as_the_cat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_cat_deepfake, when "report_it_and_move_on" went badly.

EVENT = {
    "id": "after_net_cat_deepfake",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_cat_deepfake",
        "option": "report_it_and_move_on",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Cat Marches On",
    "description": "Reporting the cat with your face did not get rid of it. The cat-you is still online, and today **a pet food company has written to you** by mistake, offering it a deal.",
    "options": [
        {
            "label": "Sign as the cat",
            "description": "Somebody ought to get paid.",
            "critical_success": "They're delighted, and the fee is splendid. All you have to do is blink slowly.",
            "success": "The money arrives, with a tin of the product.",
            "mild_success": "They pay a modest sum, mostly in cat treats.",
            "mild_failure": "They want you to sit in the box in person.",
            "failure": "They discover you're not a cat and ask for their money back.",
            "critical_failure": "You're sued by the cat account for impersonating a cat impersonating you.",
            "effects": {"happiness": "+S", "money": "+L"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Set them straight",
            "description": "You are the original face.",
            "critical_success": "They're so impressed by your honesty that they hire you to be the face of an advert for people.",
            "success": "They apologise and send a voucher.",
            "mild_success": "They apologise, but ask if you know how to reach the cat.",
            "mild_failure": "They say the cat has a better face for it.",
            "failure": "They forward your reply to the cat account, which makes a video of it.",
            "critical_failure": "They put your letter on the packet, under the heading 'Jealous'.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+L", "success": "+S"},
        },
        {
            "label": "Get a real cat to compete",
            "description": "Fight fur with fur.",
            "critical_success": "A neighbour's cat takes to it at once and gets far more likes than the fake one.",
            "success": "Your videos do well and the fake one fades a bit.",
            "mild_success": "The borrowed cat manages one good clip.",
            "mild_failure": "The borrowed cat sleeps through the whole shoot.",
            "failure": "The borrowed cat knocks your own cup off your own table.",
            "critical_failure": "The borrowed cat joins the other account.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-S"},
        },
    ],
}
