# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_spare_bin_lids [neighbours/after_neighbour_spare_bin_lids.py]: nominate_someone_else on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_spare_bin_lids, when "nominate_someone_else" went badly.

EVENT = {
    "id": "then_neighbour_spare_bin_lids",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_spare_bin_lids",
        "option": "nominate_someone_else",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Lid Election",
    "description": "Your attempt to hand the bins to someone else backfired. Now the street is to hold **a proper election for bin chief**, and your name is already on the posters.",
    "options": [
        {
            "label": "Try hard to lose",
            "key": "run_a_feeble_campaign",
            "description": "Do your very worst",
            "critical_success": "You're so wonderfully useless that a keen woman wins easily and buys you a drink.",
            "success": "You lose comfortably. Freedom.",
            "mild_success": "You just about manage to lose.",
            "mild_failure": "People really like how modest you are.",
            "failure": "Your rubbish promises prove popular.",
            "critical_failure": "You win every single vote, including your rival's.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"critical_failure": {"neighbours": "+1"}},
        },
        {
            "label": "Win it properly",
            "description": "If you must, do it well",
            "critical_success": "You win easily, with a sash and money collected from the street, and bin day has never been so smooth.",
            "success": "A clear win and a tidy street.",
            "mild_success": "You win, narrowly, and get the food caddies.",
            "mild_failure": "You lose to the man in the dressing gown and feel oddly hurt.",
            "failure": "Your leaflets go out on recycling day and are recycled.",
            "critical_failure": "Your speech insults number 9's wheelie bin, and a big row starts.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Ruin every voting paper",
            "key": "spoil_every_ballot",
            "description": "A quiet scribble in secret",
            "critical_success": "The election collapses so cheerfully that they form a rota instead, and you're last on it.",
            "success": "No result, and everyone goes home.",
            "mild_success": "They count again, then give up.",
            "mild_failure": "You're seen ruining the papers with a crayon.",
            "failure": "The rota they choose instead is just your name.",
            "critical_failure": "You're caught, fined by the residents' association and still elected.",
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
