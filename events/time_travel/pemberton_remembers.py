# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   y1987_young_pemberton [year_1987/young_pemberton.py]: any option except hide_his_clipboard on a win (in 4 to 10 days)
# --- End of story links ---

# What a kindness in 1987 (y1987_young_pemberton) grew into.

EVENT = {
    "id": "time_pemberton_remembers",
    "title": "He Always Knew It Was You",
    "once": True,
    "conditions": {"cast": {"neighbour": "met"}, "flags": ["escaped_1987"]},
    "after": [
        {
            "event": "y1987_young_pemberton",
            "option": "count_bins_with_him",
            "outcome": "win",
            "in_days": [4, 10],
        },
        {
            "event": "y1987_young_pemberton",
            "option": "tell_him_he_ll_do_this_for_life",
            "outcome": "win",
            "in_days": [4, 10],
        },
    ],
    "description": "{neighbour} is on your step with a shoebox. Inside is a clipboard page from 1987, turned brown like tea, with your name at the top of it.\n\n'I had to wait until you'd been there,' he says. 'I didn't like to mention it before.'",
    "options": [
        {
            "label": "Ask him in",
            "description": "He's waited long enough.",
            "critical_success": "He stays until dusk and shows you every page. You were the first friend he made on the street, and he's kept a chair free ever since.",
            "success": "You go through the box together, over a whole pot of tea. He laughs, twice.",
            "mild_success": "He sits on the edge of the sofa and says you've changed the wallpaper.",
            "mild_failure": "He notices your bins on the way in, and can't quite let it go.",
            "failure": "He wants to know about the gap between then and now. You haven't an answer that fits on the form.",
            "critical_failure": "He's brought every page since, too. It's one o'clock in the morning, and you're only up to 1991.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "+1"}},
        },
        {
            "label": "Say it must have been a relative",
            "description": "The simplest lie is usually best.",
            "critical_success": "'Of course,' he says, and winks. Nobody has ever seen him wink. It never comes up again.",
            "success": "'You look very like your family,' he says kindly, and leaves you the page.",
            "mild_success": "He says 'hm', and it's a warm sort of 'hm'.",
            "mild_failure": "He turns the page over. There's a drawing. It has your exact shoes.",
            "failure": "He's hurt, and shuts the box.",
            "critical_failure": "He asks you to sign something. He has the 1987 signature with him.",
            "conduct": "shifty",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Finish the count",
            "description": "There were two sides to that road.",
            "critical_success": "You do the whole street, then and now, side by side. The numbers match at last. He takes off his hat.",
            "success": "You walk it together with two pencils. Number nine still has two bins.",
            "mild_success": "Your knees aren't what they were in 1987, and that was last week.",
            "mild_failure": "It rains, and the ink runs. He says it's in his head anyway.",
            "failure": "You disagree about whether a food waste caddy counts as a bin. It gets quite heated.",
            "critical_failure": "The street has been watching you both count bins in the dark. Somebody has written to the council.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": 15},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
