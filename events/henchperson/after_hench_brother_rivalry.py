# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hench_brother_rivalry [henchperson/brother_rivalry.py]: settle_it_with_a_fetching_contest on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows hench_brother_rivalry, when "settle_it_with_a_fetching_contest" went badly.

EVENT = {
    "id": "after_hench_brother_rivalry",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "hench_brother_rivalry",
        "option": "settle_it_with_a_fetching_contest",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["has_henchperson"]},
    "title": "The Fetching Rematch",
    "description": "That fetching contest did not go to plan, and your little brother says it proved nothing. He has turned up in a homemade cape, carrying a tray, to **audition again**.",
    "options": [
        {
            "label": "Give him a fair test",
            "key": "give_him_a_fair_trial",
            "description": "Three fetches, scored out of ten",
            "critical_success": "He fetches tea, slippers and a missing coin purse. You've rarely been so well looked after.",
            "success": "Three decent fetches. He's thrilled with his score.",
            "mild_success": "Two fetches and one very old sock.",
            "mild_failure": "He brings the wrong thing each time, proudly.",
            "failure": "He brings you the entire fridge drawer.",
            "critical_failure": "He fetches Mr Pemberton's ceremonial hat. Mr Pemberton would like a word.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Make him a junior title",
            "description": "Deputy Under-Fetcher",
            "critical_success": "He is so honoured that he does your chores for a week without being asked.",
            "success": "He accepts the badge with solemn joy.",
            "mild_success": "He accepts, then crosses out 'Junior'.",
            "mild_failure": "He wants it laminated, today.",
            "failure": "He says it's an insult and storms off.",
            "critical_failure": "He recruits three friends as Under-Under-Fetchers. They eat everything.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell him it's over",
            "description": "No more contests, ever",
            "critical_success": "He takes it surprisingly well and makes you a cup of tea, purely as a brother.",
            "success": "He shrugs and goes to find something else to be chief of.",
            "mild_success": "He agrees, but keeps the cape on to make a point.",
            "mild_failure": "He follows you about, fetching things in silence.",
            "failure": "He sulks under the table through dinner.",
            "critical_failure": "He sets up a rival henching business and takes your best mug as stock.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
