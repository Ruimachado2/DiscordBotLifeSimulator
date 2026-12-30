# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_bouncy_castle_launch [freak_accidents/bouncy_castle_launch.py]: throw_a_rope_to_the_vicar on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_bouncy_castle_launch, when "throw_a_rope_to_the_vicar" went badly.

EVENT = {
    "id": "after_freak_bouncy_castle_launch_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_bouncy_castle_launch",
        "option": "throw_a_rope_to_the_vicar",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Your Side of the Story",
    "description": "Your rope throw to the vicar at the church fete did not go to plan. Now the parish magazine is running a full page on **The Rope Incident**, and the editor would like a word before the vicar gets theirs in.",
    "options": [
        {
            "label": "Give an honest account",
            "description": "Own up to your aim.",
            "critical_success": "Your confession is so charming that the whole parish sends you cake.",
            "success": "It's printed fairly and people are kind.",
            "mild_success": "They cut it down to one line, but a nice one.",
            "mild_failure": "The headline reads 'I Meant It, Says Thrower'.",
            "failure": "They print your quote under a photo of the trifle table.",
            "critical_failure": "A misprint turns 'rope' into something that needs a second issue to correct.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Blame the wind",
            "description": "It was a very unusual gust.",
            "critical_success": "The weather column backs you up and your name is completely cleared.",
            "success": "Most readers accept it. It was blowy.",
            "mild_success": "A few raised eyebrows, nothing more.",
            "mild_failure": "The vicar's account mentions that the wind had dropped.",
            "failure": "Three witnesses write in.",
            "critical_failure": "The editor prints a diagram of your throw, with arrows.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Offer to mend things",
            "description": "Volunteer to run the next fete's rope stall.",
            "critical_success": "Your hoopla stall raises a record sum and you're the hero of the roof fund.",
            "success": "A good day on the stall and all is forgiven.",
            "mild_success": "You run it, and nobody gets tied up.",
            "mild_failure": "You spend the day untangling.",
            "failure": "You catch the tea urn.",
            "critical_failure": "You lasso the gazebo and the whole stall pays the damages, meaning you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
