# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_autocomplete_you [internet_fame/autocomplete_you.py]: never_search_your_name_again on a win (in 2 to 8 days)
# May book:
#   then_net_autocomplete_you [internet_fame/then_net_autocomplete_you.py]: invite_them_for_a_walk on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_autocomplete_you, when "never_search_your_name_again" went well.

EVENT = {
    "id": "after_net_autocomplete_you",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_autocomplete_you",
        "option": "never_search_your_name_again",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Shoe Enthusiast",
    "description": "You walked away from the search bar and got some fresh air. The internet, however, has not finished: a polite stranger has turned up **wanting to see your left shoe**.",
    "options": [
        {
            "label": "Show them the shoe",
            "description": "Let them have their look.",
            "critical_success": "They declare it the finest ordinary shoe they've seen and pay for a photograph.",
            "success": "They look, nod and leave completely satisfied. So does the internet.",
            "mild_success": "They look for a very long time, then thank you.",
            "mild_failure": "They ask to see the right one too, for comparison.",
            "failure": "They say it's not the same shoe.",
            "critical_failure": "They post that you're hiding the real shoe, and more of them arrive.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Invite them for a walk",
            "description": "It worked for you.",
            "critical_success": "They forget all about shoes, and you gain a cheerful walking companion.",
            "success": "A pleasant stroll. They go home with rosier cheeks.",
            "mild_success": "A nice walk, though they keep glancing down.",
            "mild_failure": "They walk a pace behind, watching your left foot.",
            "failure": "Their questions cover the whole walk and part of the bus home.",
            "critical_failure": "They lose you in the park and report the shoe missing.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Answer the door barefoot",
            "description": "No shoe, no question.",
            "critical_success": "They're so baffled that they give up the hobby and take up pottery.",
            "success": "They have nothing to look at and go.",
            "mild_success": "They go, after asking where it is.",
            "mild_failure": "They ask to wait until you put it on.",
            "failure": "You step on a plug while being mysterious.",
            "critical_failure": "The barefoot photo starts a whole new set of theories.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
