# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_selfish_whip_round [conduct/selfish_flat_tyre.py]: offer_a_reward on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_selfish_whip_round, when "offer_a_reward" went badly.

EVENT = {
    "id": "after_conduct_selfish_whip_round",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_selfish_whip_round",
        "option": "offer_a_reward",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_selfish"]},
    "title": "People Want to Watch",
    "description": "Offering money didn't get you out of the library's revolving door. You're free now, but today the librarian hands you a printed card: **'You are now a Local Attraction.'** People want to see you get stuck again.",
    "options": [
        {
            "label": "Charge for the show",
            "description": "If they want you in the door, they can pay.",
            "critical_success": "The queue goes round the block. You've never made money so easily standing still.",
            "success": "A full hat and a comfy cushion. Not bad work.",
            "mild_success": "A few small coins, and one button.",
            "mild_failure": "They watch from the window for nothing.",
            "failure": "You're fined for running an attraction on library premises.",
            "critical_failure": "You get stuck for real, and they ask for their money back.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
            "conduct": "selfish",
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Help the next one out",
            "description": "Somebody else is in there now.",
            "critical_success": "You free an old man who turns out to be very rich and very grateful, and he presses a thick envelope on you. More than that, people look at you differently.",
            "success": "You give one good push and don't ask for a thing. It feels strange and nice.",
            "mild_success": "You get him out, and yourself half in.",
            "mild_failure": "He didn't want to come out.",
            "failure": "You push the wrong way and he goes round forty times.",
            "critical_failure": "You're both in it, and he's charging you.",
            "critical_success_effects": {"money": 500},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Use the back door",
            "description": "Forever.",
            "critical_success": "The back door leads past the returns trolley, where you find a tenner as a bookmark and nobody ever stares again.",
            "success": "Quiet, dignified, unstared-at.",
            "mild_success": "It works, if you go past the bins.",
            "mild_failure": "Mrs Quill says it's staff only, in a whisper that lasts.",
            "failure": "It's a revolving door too.",
            "critical_failure": "It's alarmed, and everyone comes to look.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
