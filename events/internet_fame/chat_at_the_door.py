# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_stream_marathon [internet_fame/stream_marathon.py]: go_the_full_distance (in 4 to 9 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "net_chat_at_the_door",
    "after": {
        "event": "net_stream_marathon",
        "option": "go_the_full_distance",
        "outcome": "any",
        "in_days": [4, 9],
    },
    "min_age": 18,
    "title": "Chat's at the Door",
    "description": "You open the curtains, and there are about sixty of them on the pavement. You don't know their faces, but one's wearing a sign that says 'toastlord_88'. It's **your chat**. They watched every hour of the stream you did. It's stopped now, and they don't know what to do with their evenings.",
    "options": [
        {
            "label": "Invite them in",
            "description": "Sixty people. Two chairs.",
            "conduct": "kind",
            "critical_success": "It's the quietest, oddest, loveliest party you've ever had. They take turns on the chairs. Two of them get married. toastlord_88 does all the washing-up and turns out to be a judge.",
            "success": "They're shy, they've brought crisps, and they say 'lol' out loud. You wave them off at midnight, and miss them.",
            "mild_success": "They mostly stand in the hall and look at the lamp. 'It's smaller than I thought,' says one.",
            "mild_failure": "They talk all at once, very fast, and scroll up the stairs.",
            "failure": "Somebody says something about pineapple on pizza. They have to be separated with a mop.",
            "critical_failure": "They won't leave. They're watching you sleep. They're taking it in turns, and they're commenting.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 25},
        },
        {
            "label": "Go live from the window",
            "description": "Give them what they came for.",
            "critical_success": "You wave. Sixty phones go up. Ninety thousand people watch you make a cup of tea through a curtain, and somebody pays you to do it again.",
            "success": "You read their names out, one by one, to their real faces. The donations come in from four feet away.",
            "mild_success": "You do ten minutes with the lamp. They cheer the lamp.",
            "mild_failure": "The signal's awful. They can hear you perfectly well, but they'd rather wait for it to load.",
            "failure": "You're live, and you've forgotten that you're in your pants.",
            "critical_failure": "You lean out too far and go all the way. Sixty people film it and not one of them catches you. toastlord_88 types 'F', to say goodbye.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M", "health": -15},
            "deadly": "Fell out of a window while waving to toastlord_88",
        },
        {
            "label": "Tell them to go outside",
            "description": "They are outside. Further outside.",
            "conduct": "honest",
            "critical_success": "You send them to the park. They send you a picture of a duck, all sixty of them, one at a time. They're a walking club now, and it's got a waiting list.",
            "success": "They go. One comes back to say that there's a sky.",
            "mild_success": "They go as far as the bus shelter. It's a start.",
            "mild_failure": "They ask what the rules are for outside. You're there an hour.",
            "failure": "'You've changed,' says toastlord_88. They unfollow you, on foot, in silence, one after another.",
            "critical_failure": "They enjoy outside so much that three of them need fetching down from the crane.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
