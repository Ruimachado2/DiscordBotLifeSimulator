# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_pen_on_a_chain [post_office/pen_on_a_chain.py]: make_it_work on a loss (in 2 to 8 days)
# May book:
#   then_post_pen_on_a_chain [post_office/then_post_pen_on_a_chain.py]: take_her_some_biscuits on a win (in 2 to 8 days)
# --- End of story links ---

# Follows post_pen_on_a_chain, when "make_it_work" went badly.

EVENT = {
    "id": "after_post_pen_on_a_chain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "post_pen_on_a_chain",
        "option": "make_it_work",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Pen's Revenge",
    "description": "Your struggle with the post office counter pen ended in **defeat**. The postmistress has not forgotten, and there is now a card in the window with your description on it.",
    "options": [
        {
            "label": "Offer to fix the pen",
            "description": "Bring ink and say sorry.",
            "critical_success": "It writes like silk. The postmistress tears up the card and pays you for your time.",
            "success": "It works, and your name is cleared.",
            "mild_success": "It only works on Tuesdays, but that's good enough.",
            "mild_failure": "You get ink to the elbows.",
            "failure": "The chain winds round your wrist and she has to fetch cutters.",
            "critical_failure": "Ink goes over a tray of stamps, and you buy the lot.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Take her some biscuits",
            "description": "Good ones, not the broken ones.",
            "critical_success": "You get a cup of tea behind the counter, a privilege not granted in years.",
            "success": "The card comes down.",
            "mild_success": "The card moves to a smaller window.",
            "mild_failure": "She takes the biscuits and leaves the card.",
            "failure": "She isn't eating biscuits this month, and says so crossly.",
            "critical_failure": "The queue eats them and she blames you for the crumbs.",
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Post everything online now",
            "description": "Never face the pen again.",
            "critical_success": "It is quick, easy and you discover you have been overpaying for something for years.",
            "success": "Smooth and painless.",
            "mild_success": "It works after only five passwords.",
            "mild_failure": "The website asks you to print, sign and post it.",
            "failure": "You lock yourself out of everything.",
            "critical_failure": "You pay the same fee three times.",
            "effects": {"intelligence": "+S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
