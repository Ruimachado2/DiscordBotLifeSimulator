# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_darts_double_top [sports_and_competitions/darts_double_top.py]: let_gary_have_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows sport_darts_double_top, when "let_gary_have_it" went badly.

EVENT = {
    "id": "after_sport_darts_double_top_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_darts_double_top",
        "option": "let_gary_have_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Before the League Committee",
    "description": "Word of how you **tried to hand Gary the match** has reached the darts league committee. Three people with very serious cardigans want to see you in the back room of the Dog & Whistle.\n\nThe charge is 'unsporting generosity'.",
    "options": [
        {
            "label": "Plead guilty",
            "description": "You were only being nice.",
            "critical_success": "The committee is so moved that they rename a trophy after you, and Gary buys you a drink.",
            "success": "A gentle telling-off and a packet of crisps.",
            "mild_success": "You're let off, provided you wash the dartboard.",
            "mild_failure": "Guilty. You're fined for the biscuit fund.",
            "failure": "Guilty. You're on scorekeeping duty until spring, and your sums are questioned weekly.",
            "critical_failure": "Guilty. Your photo goes up behind the bar, upside down.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "honest",
            "money_lost": {"mild_failure": "-XS", "failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Deny everything",
            "description": "That was your very best throw.",
            "critical_success": "You argue it so convincingly that the committee apologises and Gary offers to carry your darts.",
            "success": "They believe you're simply that bad. Case closed.",
            "mild_success": "Case closed, though you're offered beginners' lessons.",
            "mild_failure": "They ask you to repeat your best throw. You cannot.",
            "failure": "Gary gives evidence, with diagrams.",
            "critical_failure": "You swear on the fruit machine and it pays out to Gary. The room takes this as a sign.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Challenge Gary, properly",
            "description": "Settle it with darts.",
            "critical_success": "You hit the winning number with your first throw. The committee stands up and the prize money is yours.",
            "success": "You win fair and square, and Gary shakes your hand.",
            "mild_success": "A close one that you only just take. Gary's delighted anyway, and so is everybody.",
            "mild_failure": "You lose narrowly and Gary mentions your elbows.",
            "failure": "You lose without even hitting the board, and buy everyone a drink.",
            "critical_failure": "Your dart goes through the committee chairman's cardigan. You're paying for a new one.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
