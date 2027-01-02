# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_pantomime_dame_chemist [celebrity_encounters/pantomime_dame_chemist.py]: let_her_go_ahead_of_you on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_pantomime_dame_chemist, when "let_her_go_ahead_of_you" went badly.

EVENT = {
    "id": "after_celeb_pantomime_dame_chemist_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_pantomime_dame_chemist",
        "option": "let_her_go_ahead_of_you",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Apology Trifle",
    "description": "After what happened in the chemist's queue, Dame Dolly Bunting is on your doorstep in full stage costume. She is holding **a sorry trifle the size of a washing-up bowl**.",
    "options": [
        {
            "label": "Ask her in",
            "description": "Get two spoons",
            "critical_success": "She tells theatre stories until midnight and leaves you front-row seats for life.",
            "success": "A splendid afternoon of trifle and gossip.",
            "mild_success": "Lovely, though she's very loud for indoors.",
            "mild_failure": "She stays for three meals.",
            "failure": "Her hat knocks over your lampshade.",
            "critical_failure": "She rehearses the custard scene in your front room. The sofa will never recover.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Ask for a part instead",
            "description": "Back half of the cow",
            "critical_success": "Your back legs are the best part of the show. There's a fee and the crowd stands to clap.",
            "success": "A fine cow. The audience loves you.",
            "mild_success": "The cow goes mostly in one direction.",
            "mild_failure": "You can't see and you sit on a child's coat.",
            "failure": "The front half and you fall out.",
            "critical_failure": "The cow splits in two over the orchestra.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
        },
        {
            "label": "Accept it on the step",
            "description": "Kindly but briefly",
            "critical_success": "She curtsies, touched that you are so calm about it, and leaves the trifle, the bowl and a voucher.",
            "success": "You swap thank-yous. The trifle is excellent.",
            "mild_success": "She performs the apology anyway, to the street.",
            "mild_failure": "The bowl slips and you wear the top layer.",
            "failure": "She feels you don't want her and complains very loudly.",
            "critical_failure": "She insists on an encore and wakes the whole road.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_gained": {"critical_success": "+XS"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
