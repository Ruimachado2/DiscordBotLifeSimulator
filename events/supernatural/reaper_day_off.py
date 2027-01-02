# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_reaper_returns [supernatural/reaper_returns.py]: put_the_kettle_on on a win (in 8 to 22 days)
# May book:
#   super_reaper_blanket [supernatural/reaper_blanket.py]: teach_him_a_hobby on high success (in 6 to 18 days)
# --- End of story links ---

# Death, after tea with you, tries taking a day off.

EVENT = {
    "id": "super_reaper_day_off",
    "title": "Death's Day Off",
    "once": True,
    "after": {
        "event": "super_reaper_returns",
        "option": "put_the_kettle_on",
        "outcome": "win",
        "in_days": [8, 22],
    },
    "description": "Death is on the step in a short-sleeved black cloak. 'After that last cup of tea I asked for time off,' he says. 'My first day off since the Black Death. Nobody anywhere is allowed to die until five o'clock. I don't know what people do with these days. You seem to know.'",
    "options": [
        {
            "label": "Take him to the seaside",
            "description": "Chips. Deckchairs. Scythe in a golf bag.",
            "critical_success": "He builds a sandcastle with a tiny graveyard and declares it the best day in seven hundred years. He buys you the big ice cream.",
            "success": "Chips by the sea. A seagull steals one and, just this once, lives.",
            "mild_success": "Windy, but he likes the wind.",
            "mild_failure": "He can't work a deckchair. Nobody can.",
            "failure": "He paddles, and every crab on the beach comes to complain.",
            "critical_failure": "He checks his clipboard at three, turns pale, which is not easy for him, and leaves you to find your own way home.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "health": "+S"},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach him a hobby",
            "description": "Something with no sharp edges.",
            "critical_success": "He takes to watercolours. His first is a portrait of you, very alive, and it sells for a startling sum.",
            "success": "Crochet. He's a natural. You get a black tea cosy.",
            "mild_success": "He tries birdwatching and apologises to each one.",
            "mild_failure": "He picks gardening and everything goes brown.",
            "failure": "He picks bread making. The yeast dies.",
            "critical_failure": "He picks sword fighting.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Do all your most dangerous jobs while you can't die",
            "description": "Gutters. Fuse box. The top shelf.",
            "critical_success": "The gutters are clear, the aerial's straight and behind the boiler you find a tin of old money. A flawless day.",
            "success": "You fall off the roof twice, harmlessly, and get loads done.",
            "mild_success": "You do the gutters and feel invincible, briefly.",
            "mild_failure": "You can't die, but it turns out you can still bruise.",
            "failure": "You're still up the ladder at one minute past five.",
            "critical_failure": "You've got your watch wrong. It's been six for an hour.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "money": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let him sit quietly with a magazine",
            "description": "That's a day off too.",
            "critical_success": "He does the crossword in pen, falls asleep and wakes so rested that he rubs one name off his list and won't say whose.",
            "success": "A peaceful afternoon. He sighs contentedly, and every clock stops politely.",
            "mild_success": "He reads the problem page and worries about strangers.",
            "mild_failure": "He keeps asking the time.",
            "failure": "He reads the obituaries and gets cross about mistakes.",
            "critical_failure": "He dozes off in your chair and it's cold for a week.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
