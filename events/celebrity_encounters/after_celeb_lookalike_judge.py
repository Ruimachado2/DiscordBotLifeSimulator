# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_lookalike_judge [celebrity_encounters/lookalike_judge.py]: declare_a_fourteen_way_tie on a loss (in 2 to 8 days)
# May book:
#   then_celeb_lookalike_judge [celebrity_encounters/then_celeb_lookalike_judge.py]: settle_it_with_a_sing_off on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_lookalike_judge, when "declare_a_fourteen_way_tie" went badly.

EVENT = {
    "id": "after_celeb_lookalike_judge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_lookalike_judge",
        "option": "declare_a_fourteen_way_tie",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Elvises Would Like a Word",
    "description": "Your **fourteen-way tie at the lookalike contest** did not solve anything. A small group of Elvises is outside, in full sparkly costumes, asking for a proper decision.",
    "options": [
        {
            "label": "Pick one at last",
            "description": "Brave, foolish or both",
            "critical_success": "You choose so wisely that all the others weep and agree. Peace returns and you get the best chips.",
            "success": "A winner is named and they mostly shake hands.",
            "mild_success": "You pick a winner. There is unhappy clapping and a shrug.",
            "mild_failure": "Thirteen Elvises sneer at you at once.",
            "failure": "You pick a man who was only delivering leaflets.",
            "critical_failure": "The rest follow you home singing, and one sits on your gnome.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Settle it with a sing-off",
            "description": "Out on the pavement",
            "critical_success": "The finest night's music the street has ever known. Hats fill with coins and you're given the lot.",
            "success": "A splendid show and a clear winner by volume.",
            "mild_success": "It ends at a sensible hour, just.",
            "mild_failure": "All fourteen pick the same song.",
            "failure": "The neighbours come out in dressing gowns, furious.",
            "critical_failure": "A dancing Elvis hip breaks your front fence.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Put on a fake Elvis hairstyle",
            "key": "put_on_a_fake_quiff_and_join_them",
            "description": "Fifteen-way tie",
            "critical_success": "You're so good they crown you King and all differences are forgotten.",
            "success": "They welcome you like a brother and go home singing.",
            "mild_success": "They accept you, on a trial basis.",
            "mild_failure": "Your fake hair slides down over one eye.",
            "failure": "Both groups say you belong to them.",
            "critical_failure": "The glue from your fake sideburns won't come off for a week and your face is very sore.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
