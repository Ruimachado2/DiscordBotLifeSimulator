# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_kevin_is_missing [internet_fame/kevin_is_missing.py]: close_the_page_and_wait_by_the_window on a win (in 6 to 15 days); search_the_whole_town on mild success or high success (in 6 to 15 days)
# --- End of story links ---

# Kevin came back. Days later, he brings company.

EVENT = {
    "id": "net_kevin_brings_family",
    "title": "Kevin Has News",
    "description": "Kevin is on the ledge. So is a tidy grey pigeon the comments will soon call Pauline, and two chicks who look like bits of felt. Kevin puffs out his chest. The internet has not been told. You have your phone in your hand.",
    "once": True,
    "after": [
        {
            "event": "net_kevin_is_missing",
            "option": "search_the_whole_town",
            "outcome": ["success", "mild_success"],
            "in_days": [6, 15],
        },
        {
            "event": "net_kevin_is_missing",
            "option": "close_the_page_and_wait_by_the_window",
            "outcome": "win",
            "in_days": [6, 15],
        },
    ],
    "options": [
        {
            "label": "Announce the babies",
            "description": "Exclusive.",
            "critical_success": "The photo crashes two websites. A nappy company sponsors a pigeon, for the first time in history, and pays you.",
            "success": "The fans weep openly. The follower count goes through the roof.",
            "mild_success": "Most are delighted. Some are upset that Kevin is taken.",
            "mild_failure": "You get the chicks' best side, which they do not have.",
            "failure": "A rival pigeon account claims the chicks are not his.",
            "critical_failure": "Pauline objects to the photo in the most direct way a pigeon can.",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Keep them off the internet",
            "description": "A family deserves a ledge in peace.",
            "critical_success": "Nobody ever knows. Every morning is yours and theirs, and it is the best part of your day for a long while.",
            "success": "You put the phone down and put the toast out. Lovely.",
            "mild_success": "You manage until teatime, then post only a feather.",
            "mild_failure": "A neighbour posts them anyway.",
            "failure": "Fans assume you're hiding something terrible and camp on the pavement.",
            "critical_failure": "The chicks move into your coat hood and will not leave.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "checks": {"stress": -1},
        },
        {
            "label": "Build them a proper pigeon house",
            "description": "Kevin has responsibilities now.",
            "critical_success": "It has a porch, a weathervane and a tiny letterbox. Pigeon Homes Monthly puts it on the cover.",
            "success": "A sturdy little house. Pauline inspects it and moves in.",
            "mild_success": "They use it as a toilet and sleep on the ledge.",
            "mild_failure": "Sparrows move in first.",
            "failure": "It falls off the wall, empty, thank goodness.",
            "critical_failure": "You fall off the stepladder with a hammer in your hand.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Introduce {pet}",
            "description": "The two households should meet.",
            "critical_success": "{pet} and the chicks fall asleep in a heap. The video is the nicest thing on the internet all year.",
            "success": "{pet} is on best behaviour and is allowed to watch.",
            "mild_success": "{pet} and Kevin stare at each other until one of you gives up.",
            "mild_failure": "{pet} sneezes on a chick. Pauline takes a dim view.",
            "failure": "Kevin chases {pet} under the bed.",
            "critical_failure": "There are feathers everywhere, none of them serious, all of them filmed.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": 1},
        },
    ],
}
