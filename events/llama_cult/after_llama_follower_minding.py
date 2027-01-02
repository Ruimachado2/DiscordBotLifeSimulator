# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_follower_minding [llama_cult/follower_llama_minding.py]: read_him_the_list on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_follower_minding, when "read_him_the_list" went badly.

EVENT = {
    "id": "after_llama_follower_minding",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["llama_follower"],
    },
    "after": {
        "event": "llama_follower_minding",
        "option": "read_him_the_list",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "A New List",
    "description": "Reading Bartholomew his list of things not to find out was not your finest hour. The elders need a new, secret list, and they think **you know where the old one went wrong**.",
    "options": [
        {
            "label": "Help them write it",
            "description": "Carefully, in another room",
            "critical_success": "Your list is very careful and secret, written in code. The elders are deeply moved.",
            "success": "A sensible list, locked in a biscuit tin.",
            "mild_success": "Mostly secret, though he heard 'carrot'.",
            "mild_failure": "You read it back aloud, near the window.",
            "failure": "You leave it on the seat of a chair he likes.",
            "critical_failure": "He's been behind the curtain the whole time. He now knows forty new things.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "critical_failure": {"cult": "-2"},
                "failure": {"cult": "-1"},
            },
        },
        {
            "label": "Make it up to him",
            "description": "A large bag of apologetic carrots",
            "critical_success": "He forgives you completely and rests his chin on your head for an hour. Heaven.",
            "success": "He accepts the carrots with a soft hum.",
            "mild_success": "He takes the carrots but stays cross about it.",
            "mild_failure": "He wanted parsnips.",
            "failure": "He turns his back and eats them facing the wall.",
            "critical_failure": "He eats the carrots, the bag and the pocket they came from.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say it was someone else",
            "description": "There were many keen readers",
            "critical_success": "The blame lands on nobody in particular and you're praised for your honesty, oddly.",
            "success": "They believe you.",
            "mild_success": "They half believe you and give you a long look.",
            "mild_failure": "The person you blamed can prove they were somewhere else.",
            "failure": "Bartholomew looks straight at you and hums.",
            "critical_failure": "The man you blamed is the chief elder.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"failure": {"cult": "-1"}, "critical_failure": {"cult": "-2"}},
        },
    ],
}
