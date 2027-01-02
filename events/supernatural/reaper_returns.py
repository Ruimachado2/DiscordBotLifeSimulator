# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_reaper_wrong_door [supernatural/reaper_wrong_door.py]: invite_him_in_for_a_cuppa on a win (in 6 to 20 days)
# May book:
#   super_reaper_day_off [supernatural/reaper_day_off.py]: put_the_kettle_on on a win (in 8 to 22 days)
# --- End of story links ---

# Death comes back for another cuppa.

EVENT = {
    "id": "super_reaper_returns",
    "title": "Death Brought Biscuits",
    "description": "Another knock. It's Death, scythe leaned politely against the porch, holding a packet of ginger nuts. 'Not business,' he says quickly. 'You gave me tea that time. Nobody gives me tea. Mr Henderson hid in a wardrobe.'",
    "once": True,
    "after": {
        "event": "super_reaper_wrong_door",
        "option": "invite_him_in_for_a_cuppa",
        "outcome": "win",
        "in_days": [6, 20],
    },
    "options": [
        {
            "label": "Put the kettle on",
            "description": "Two sugars, you remember.",
            "critical_success": "You remember the two sugars without asking. He's so moved he crosses something off his clipboard and won't say what. You feel marvellous.",
            "success": "A fine hour. He tells you which of your worries will never happen.",
            "mild_success": "Good tea, slightly awkward silences. He's not used to visiting.",
            "mild_failure": "He leaves his biscuit in the tea too long and is upset about it for the rest of the visit.",
            "failure": "The milk goes sour as soon as he looks at it. He apologises over and over.",
            "critical_failure": "He gets comfortable. He gets very comfortable. Your houseplants don't survive the afternoon.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "health": "+S",
                "stress": "-M",
            },
        },
        {
            "label": "Ask about your dates",
            "description": "Just a peek at the clipboard.",
            "critical_success": "He covers the page, then winks, if a skull can. 'Not for ages,' he says. You walk on air for a week.",
            "success": "'I can't say. But I wouldn't cancel any holidays.' That's good enough.",
            "mild_success": "He says it's confidential, but hums something cheerful.",
            "mild_failure": "He flips through pages, frowns, and won't say at what.",
            "failure": "'Funny you should ask,' he says, then refuses to finish.",
            "critical_failure": "He reads you the whole page, including the bit about the stairs. Now you can't use stairs.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Play him at snap, for biscuits",
            "key": "play_him_at_snap_again_for_biscuits",
            "description": "Only biscuits, mind.",
            "critical_success": "You take the whole packet. He's delighted to lose to a friend.",
            "success": "You win six ginger nuts, fair and square.",
            "mild_success": "It's a draw. You split the packet.",
            "mild_failure": "He wins most of them and stares at you while he eats them.",
            "failure": "He wins every biscuit and then your emergency chocolate.",
            "critical_failure": "He slams his card down so hard that the table ages two hundred years.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
        },
        {
            "label": "Say you're busy",
            "description": "Politely. Very politely.",
            "critical_success": "He quite understands, leaves the biscuits and a note: 'No rush. Genuinely.'",
            "success": "He nods, leaves the packet and drifts off to find Mr Henderson.",
            "mild_success": "He looks a little hurt. So does the scythe.",
            "mild_failure": "He waits in the porch in case you stop being busy.",
            "failure": "He takes the biscuits with him.",
            "critical_failure": "He makes a small mark by your name, sees you watching, and hastily rubs most of it out.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
