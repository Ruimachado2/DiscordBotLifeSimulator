# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_door_to_door_hoover [alien_abduction/door_to_door_hoover.py]: say_you_re_not_interested on a win (in 2 to 8 days)
# May book:
#   then_alien_door_to_door_hoover [alien_abduction/then_alien_door_to_door_hoover.py]: invite_it_in_for_tea on a win (in 2 to 8 days)
# --- End of story links ---

# Follows alien_door_to_door_hoover, when "say_you_re_not_interested" went well.

EVENT = {
    "id": "after_alien_door_to_door_hoover",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_door_to_door_hoover",
        "option": "say_you_re_not_interested",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Customer Satisfaction",
    "description": "A few days after you **politely turned down the Hoovermatic 9000**, the little grey salesperson is back with a clipboard. It would like to know how you rated the experience of not buying anything.",
    "options": [
        {
            "label": "Fill in the survey",
            "description": "Five stars for going away",
            "critical_success": "Your comments win it Salesbeing of the Month. It returns with a huge hamper and a tearful bow.",
            "success": "It reads your answers, glows gently and hands you a free dustpan.",
            "mild_success": "It accepts the survey, then has two follow-up questions.",
            "mild_failure": "There are forty pages, and page nine is about your carpet.",
            "failure": "You tick 'very satisfied', which counts as an order for a brochure every hour.",
            "critical_failure": "Your low score makes it weep on your step until the neighbours come out.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Invite it in for tea",
            "description": "It looks like it's had a long day",
            "critical_success": "It confides that nobody ever offers tea. It hoovers your whole house for free, out of sheer joy.",
            "success": "A charming half hour. It tells you all about rugs of the outer planets.",
            "mild_success": "It drinks the tea through its tie and leaves a small damp ring.",
            "mild_failure": "It takes the invitation as interest and opens the suitcase.",
            "failure": "It demonstrates on the tea, the biscuits and the tablecloth.",
            "critical_failure": "It hoovers up your teapot and can't find the button to give it back.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hide behind the sofa",
            "description": "You are not in",
            "critical_success": "It leaves a voucher for being 'the most restful customer of the quarter'.",
            "success": "It waits, sighs and goes. You have a splendid lie on the floor.",
            "mild_success": "It goes eventually, after posting the survey through the letterbox twice.",
            "mild_failure": "It can see your feet, and says so.",
            "failure": "It peers through the window and asks about the dust back there.",
            "critical_failure": "It hoovers you out through the letterbox draught, sock first.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
