# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_rival_bake_off [cast/rival_bake_off.py]: judge_it_instead on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_rival_bake_off, when "judge_it_instead" went well.

EVENT = {
    "id": "after_cast_rival_bake_off",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_rival_bake_off",
        "option": "judge_it_instead",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"rival": "met"}},
    "title": "Judge of Everything",
    "description": "You did well as a judge at the street bake-off. So well that your rival has arrived at your door with a staff badge round their neck, to say you've been asked to judge **the marrow show**, and they've entered.",
    "options": [
        {
            "label": "Judge it fairly",
            "description": "A tape measure and complete honesty.",
            "critical_success": "Your decision is so good that even your rival shakes your hand, and the organisers pay your costs twice.",
            "success": "A clean result and no riots. You're quietly proud.",
            "mild_success": "You declare a tie and everyone grumbles equally.",
            "mild_failure": "Your rival disputes your tape measure.",
            "failure": "You drop the winning marrow.",
            "critical_failure": "The marrows roll off the table and flatten the committee.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Pass the job to Doreen",
            "description": "Let somebody with opinions do it.",
            "critical_success": "Doreen is magnificent, your rival is too frightened to argue and you eat cake in the shade.",
            "success": "She takes over gladly. You have the afternoon off.",
            "mild_success": "She takes over, and tells you how you'd have got it wrong.",
            "mild_failure": "She only agrees if you hold her coat for four hours.",
            "failure": "She and your rival argue, and they do it on your doorstep.",
            "critical_failure": "She passes it back with a list of your faults.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Enter against them",
            "description": "Stop being the judge and grow a marrow.",
            "critical_success": "Yours is a monster, your rival goes pale, and you take the prize money.",
            "success": "A handsome marrow. You beat your rival by a whisker.",
            "mild_success": "Your marrow is small but well liked.",
            "mild_failure": "Yours is really a courgette trying to be a marrow.",
            "failure": "It bursts on the way there.",
            "critical_failure": "You're found to have stuffed it with a brick.",
            "effects": {"happiness": "+L", "money": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"health": 1},
        },
    ],
}
