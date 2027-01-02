# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_coconut_shy [village_fete/coconut_shy.py]: inspect_the_posts on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fete_coconut_shy, when "inspect_the_posts" went badly.

EVENT = {
    "id": "after_fete_coconut_shy_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fete_coconut_shy",
        "option": "inspect_the_posts",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Before the Fête Committee",
    "description": "Your poking about at the coconut posts ended badly, and the stallholder has **put in a complaint**. You're to explain yourself to the Fête Committee, who meet in a tent that still smells of candyfloss.\n\nA coconut sits on the table as evidence.",
    "options": [
        {
            "label": "Accuse him back",
            "description": "Those posts were not right.",
            "critical_success": "You pick up the coconut and it comes with the table. Uproar. The stallholder refunds the whole village, and you get a reward.",
            "success": "The committee agrees to check his glue.",
            "mild_success": "They'll look into it, after the raffle.",
            "mild_failure": "You can't prove a thing.",
            "failure": "The committee chair turns out to be his cousin.",
            "critical_failure": "You bang the coconut for effect and crack the committee's best table.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Apologise handsomely",
            "description": "Get it over with.",
            "critical_success": "Your apology is so graceful that the stallholder confesses everything, in tears, and gives you the coconut.",
            "success": "All is forgiven. There's orange squash.",
            "mild_success": "Forgiven, on condition you fold chairs.",
            "mild_failure": "They want it in writing, and then again, neater.",
            "failure": "You're put in the stocks for charity.",
            "critical_failure": "You're banned from the fête until you can be trusted near a post.",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Offer to run the stall",
            "description": "Make amends and see behind the scenes.",
            "critical_success": "You run it honestly, coconuts fly everywhere, and the queue stretches to the car park. The takings are splendid.",
            "success": "A busy, happy afternoon with a share of the pennies.",
            "mild_success": "You run it, but nobody can knock a single coconut off.",
            "mild_failure": "A coconut hits you on the foot.",
            "failure": "You give away more prizes than you take in money and make up the difference.",
            "critical_failure": "A wild throw takes out the produce tent.",
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
