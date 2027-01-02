# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   vamp_castle_invitation [vampire/castle_invitation.py]: decline_politely on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows vamp_castle_invitation, when "decline_politely" went badly.

EVENT = {
    "id": "after_vamp_castle_invitation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "vamp_castle_invitation",
        "option": "decline_politely",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"form": "human"},
    "title": "A Very Wounded Count",
    "description": "The Count has not got over **your polite refusal**. A bat delivers a poem, forty verses long, titled 'On Being Left With a Spare Chair'. He waits for your response.",
    "options": [
        {
            "label": "Accept a daytime tea instead",
            "description": "Compromise, with the curtains drawn.",
            "critical_success": "You get on famously and he gives you an antique spoon, which turns out to be worth a small fortune.",
            "success": "A pleasant tea in the dark. He's much happier now.",
            "mild_success": "It's awkward, but the biscuits are good.",
            "mild_failure": "He sulks because you asked for milk.",
            "failure": "You open a curtain and there is shrieking.",
            "critical_failure": "You let in the whole afternoon, and he sends you the bill for new eyebrows.",
            "critical_success_effects": {"money": 450},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"vampires": "+1"},
                "success": {"vampires": "+1"},
                "critical_failure": {"vampires": "-2"},
            },
        },
        {
            "label": "Write a poem back",
            "description": "Meet verse with verse.",
            "critical_success": "Your sonnet moves him to tears and he declares you the finest mind of the century.",
            "success": "He's charmed and says all is forgiven.",
            "mild_success": "He likes the second line.",
            "mild_failure": "He returns it, marked in red ink. Probably ink.",
            "failure": "He replies with eighty verses.",
            "critical_failure": "You rhyme 'Count' with something unfortunate and the bats read it out all over town.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"vampires": "+1"},
                "critical_failure": {"vampires": "-1"},
            },
        },
        {
            "label": "Pretend you never got it",
            "description": "What bat?",
            "critical_success": "The bat, who hates the poem too, covers for you and goes home.",
            "success": "The bat gives up and takes it back.",
            "mild_success": "The bat doesn't believe you, but it's off duty.",
            "mild_failure": "The bat stays on your curtain rail.",
            "failure": "The bat reads it to you, all forty verses, nightly.",
            "critical_failure": "The Count arrives to read it in person, and waits on your step until you let him in.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"failure": {"vampires": "-1"}, "critical_failure": {"vampires": "-1"}},
        },
    ],
}
