# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_influencer_nan [internet_fame/influencer_nan.py]: start_a_rival_account on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_influencer_nan, when "start_a_rival_account" went well.

EVENT = {
    "id": "after_net_influencer_nan_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_influencer_nan",
        "option": "start_a_rival_account",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Family Ratings",
    "description": "You **started a rival account** to Nan's and made a proper go of it. Now her manager has sent round a letter proposing 'a ratings showdown' on Saturday.",
    "options": [
        {
            "label": "Accept the showdown",
            "description": "May the best account win",
            "critical_success": "You only just win, and Nan hugs you on air. Sponsors queue up for you both.",
            "success": "A thrilling contest, a narrow loss and a flood of new followers for you.",
            "mild_success": "It's declared a draw by the manager, who seems to have decided beforehand.",
            "mild_failure": "Nan says 'Well I never, did I?' once and takes every vote.",
            "failure": "Your livestream freezes on your worst face.",
            "critical_failure": "Halfway through you say something about her gravy that the public cannot forgive.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Propose a truce",
            "description": "Family before followers",
            "critical_success": "Nan sacks the manager, makes a pot of tea and splits a sponsor's cheque with you.",
            "success": "She agrees at once. You film something gentle together and everyone's happier.",
            "mild_success": "Truce agreed, though the manager keeps sending forms.",
            "mild_failure": "Nan agrees but keeps the best jokes for herself.",
            "failure": "The manager says you're 'clearly frightened' and posts it.",
            "critical_failure": "Your truce message goes to the manager, who publishes it as your surrender.",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Copy her catchphrase",
            "description": "Steal the magic",
            "critical_success": "Your version catches on even more, and Nan calls it 'cheeky' with tears of pride.",
            "success": "It gets big laughs and a heap of views.",
            "mild_success": "It's almost right. Fans say she moves her eyebrows better.",
            "mild_failure": "It sounds like a question nobody wants to answer.",
            "failure": "Nan's fans report you in their thousands.",
            "critical_failure": "Nan stops sending you supportive comments, and everyone notices.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
    ],
}
