# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_planning_permission_hat [bureaucracy/planning_permission_hat.py]: wear_a_normal_hat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_planning_permission_hat, when "wear_a_normal_hat" went well.

EVENT = {
    "id": "after_admin_planning_permission_hat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_planning_permission_hat",
        "option": "wear_a_normal_hat",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Flat Cap Society",
    "description": "Swapping your towering hat for a flat cap has worked out nicely. So nicely that the **Flat Cap Society** has sent a delegation: three caps, one rulebook and a question about your loyalty.",
    "options": [
        {
            "label": "Join the society",
            "description": "Meetings are Mondays. Hats stay on.",
            "critical_success": "Everyone nods, and you are now President. You get a special piece of tweed cloth and the society's small cash box.",
            "success": "A friendly bunch who talk about drizzle. You fit right in.",
            "mild_success": "You're a junior member, on the draughty chair.",
            "mild_failure": "Your cap is found to be a bit too cheeky.",
            "failure": "It costs a lot to be a member, and the drizzle talk never ends.",
            "critical_failure": "You're caught humming about tall hats, and they take your cap away in a ceremony.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Stay independent",
            "description": "Your cap, your rules.",
            "critical_success": "Your stand is so dignified that two members resign to stand with you, and bring pie.",
            "success": "They respect it. You walk home free, with a warm head.",
            "mild_success": "They respect it, coldly.",
            "mild_failure": "They follow you to the shops, being disappointed.",
            "failure": "You're added to a list of Loose Caps.",
            "critical_failure": "Your cap is snatched and held for questioning.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Show them the tall hat",
            "description": "Broaden their horizons.",
            "critical_success": "There's a long silence, then they all confess to owning tall hats. It's the party of the decade.",
            "success": "They gaze in wonder and agree to say nothing.",
            "mild_success": "One of them weeps. The others look away.",
            "mild_failure": "They call it showing off.",
            "failure": "The hat takes a member's eyebrow off on the way out of the cupboard.",
            "critical_failure": "They report you to the council, who remember that hat.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
