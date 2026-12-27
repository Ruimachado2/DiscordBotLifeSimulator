# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   y1987_young_pemberton [year_1987/young_pemberton.py]: any option on a loss (in 4 to 10 days)
# --- End of story links ---

# What a slight in 1987 (y1987_young_pemberton) grew into.

EVENT = {
    "id": "time_pemberton_still_cross",
    "title": "Exhibit A, 1987",
    "once": True,
    "conditions": {"cast": {"neighbour": "met"}, "flags": ["escaped_1987"]},
    "after": [
        {
            "event": "y1987_young_pemberton",
            "option": "count_bins_with_him",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "y1987_young_pemberton",
            "option": "tell_him_he_ll_do_this_for_life",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "y1987_young_pemberton",
            "option": "hide_his_clipboard",
            "outcome": "loss",
            "in_days": [4, 10],
        },
    ],
    "description": "{neighbour} is on your step with a clear plastic bag. In it is a clipboard page from 1987. It has your name on it, underlined.\n\n'I've been a patient man,' he says. You had no idea quite how patient.",
    "options": [
        {
            "label": "Say sorry, properly",
            "description": "It was last week. It was decades ago.",
            "critical_success": "He's quiet for a long time. Then he takes out a pencil and, very neatly, crosses you out. You both feel lighter.",
            "success": "He accepts it, and says he'd rather got used to being cross, and wonders what he'll do now.",
            "mild_success": "He accepts it 'provisionally'.",
            "mild_failure": "You laugh in the middle of it. It's nerves, but still.",
            "failure": "You apologise for the wrong thing, and now he has two.",
            "critical_failure": "You say 'it was only a clipboard'. The whole street hears what he says to that.",
            "conduct": "honest",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"neighbour": "+3"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Buy him a new clipboard",
            "description": "A good one. With a pen loop.",
            "critical_success": "He runs his thumb along the clip and has to sit down on your wall. The page goes in the recycling, on the right day.",
            "success": "He says it's a very handsome clipboard, and that there's no need to mention this again.",
            "mild_success": "He says he'd have picked the blue.",
            "mild_failure": "He's got that one already. He's got all of them.",
            "failure": "The clip is stiff, and gets him by the thumb.",
            "critical_failure": "You've left the price on, and it was reduced.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "+2"}},
        },
        {
            "label": "Deny ever having been to 1987",
            "description": "Who'd believe it?",
            "critical_success": "He can't prove it, and he's a fair man. He puts the bag away with something like respect.",
            "success": "'Then I must be mistaken,' he says. He has never been mistaken.",
            "mild_success": "He leaves, slowly, looking at your shoes.",
            "mild_failure": "He produces a photograph.",
            "failure": "He produces Val.",
            "critical_failure": "He produces a laminated chart and three witnesses, and reads it out on the green.",
            "conduct": "shifty",
            "checks": {"stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
