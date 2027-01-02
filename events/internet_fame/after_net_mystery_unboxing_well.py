# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_mystery_unboxing [internet_fame/mystery_unboxing.py]: post_it_back_unopened on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_mystery_unboxing, when "post_it_back_unopened" went well.

EVENT = {
    "id": "after_net_mystery_unboxing_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_mystery_unboxing",
        "option": "post_it_back_unopened",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "No Return Address",
    "description": "You **posted the humming box back unopened**, and it went away. Today the postal depot rings: a parcel with your name on it is humming at them and will not be sorted until you come.",
    "options": [
        {
            "label": "Collect it",
            "description": "Face the hum",
            "critical_success": "It's a thank-you hamper for your good manners, warm all the way through and delicious.",
            "success": "Inside is a pair of pleasantly warm socks and a note saying 'for keeping quiet'.",
            "mild_success": "It's a smaller box, also marked 'do not'. You keep it closed and on a high shelf.",
            "mild_failure": "You queue for two hours to sign for something that stops humming the moment you arrive.",
            "failure": "There's an extra fee for keeping it 'alive in the building'.",
            "critical_failure": "It leaps off the counter and the depot makes you pay for the damage.",
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Send it straight back",
            "description": "Do the same again",
            "critical_success": "The clerk is so impressed that you didn't open it that they give back your first postage and add a little extra.",
            "success": "Back it goes. The depot thanks you and the hum fades down the road.",
            "mild_success": "Off it goes, though you can still hear it in your sleep.",
            "mild_failure": "It comes back marked 'no, you'.",
            "failure": "You pay the postage both ways.",
            "critical_failure": "It's returned, returned again and finally left on your pillow with the bill.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_success": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Ask the clerk to open it",
            "description": "Let someone else find out",
            "critical_success": "The clerk, a brave soul, finds a cake and shares it with you, praising your generosity.",
            "success": "It's only a very contented kettle. The depot keeps it and is grateful.",
            "mild_success": "The clerk peeks, says 'hm' and seals it again without a word.",
            "mild_failure": "The clerk refuses and gives you a look for asking.",
            "failure": "Something inside sneezes. The clerk goes home early and blames you.",
            "critical_failure": "The depot is filled with humming and you're barred until further notice.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "conduct": "shifty",
        },
    ],
}
