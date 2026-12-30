# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_witness_signature [bureaucracy/witness_signature.py]: ask_the_soup_van_woman on a win (in 2 to 8 days)
# May book:
#   then_admin_witness_signature [bureaucracy/then_admin_witness_signature.py]: mind_the_van_while_she_cooks on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_witness_signature, when "ask_the_soup_van_woman" went well.

EVENT = {
    "id": "after_admin_witness_signature",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_witness_signature",
        "option": "ask_the_soup_van_woman",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Favour Returned",
    "description": "The soup van woman **signed your form**, and she has not forgotten it. Now she needs someone respectable to witness her new soup, and you are the nearest thing she knows.",
    "options": [
        {
            "label": "Taste it solemnly",
            "description": "Spoon up, face straight",
            "critical_success": "It is the finest soup in living memory. She names it after you and your lunches are on the house.",
            "success": "Delicious. You sign, and she fills your flask.",
            "mild_success": "It's good, if heavy on the parsnip.",
            "mild_failure": "You're not sure what's in it and she won't say.",
            "failure": "It's so peppery you can't speak to witness anything.",
            "critical_failure": "Your stomach gives its own statement, all night.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Mind the van while she cooks",
            "description": "Be useful",
            "critical_success": "You sell out in an hour and she splits the takings with a kiss on the forehead.",
            "success": "A brisk, happy shift and your share of the tin.",
            "mild_success": "You serve a few bowls and spill only two.",
            "mild_failure": "You give out too much change.",
            "failure": "The urn boils over onto the price list.",
            "critical_failure": "The handbrake goes and you meet a bollard. The bumper comes off.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Witness it unseen",
            "description": "You trust her completely",
            "critical_success": "She is so touched by your faith that she gives you a lifetime of bread rolls.",
            "success": "You sign with a flourish and she beams.",
            "mild_success": "You sign, then she makes you try it anyway.",
            "mild_failure": "She's hurt that you won't taste it.",
            "failure": "The form says you've eaten three bowls. Someone checks.",
            "critical_failure": "You've signed up as her official taster for the whole county, weekly.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
