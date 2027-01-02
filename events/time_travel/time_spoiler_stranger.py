# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_spoiler_stranger [time_travel/after_time_spoiler_stranger.py]: hear_him_out on a win (in 2 to 8 days)
# --- End of story links ---

# The Spoiler

EVENT = {
    "id": "time_spoiler_stranger",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.6,
    "title": "The Spoiler",
    "description": "A breathless stranger in a very shiny jumpsuit grabs your sleeve on the high street. 'I'm from next Thursday,' he says. 'I've got to tell you who did it.'\n\nYou have been watching a murder mystery all week. You have not finished it.",
    "options": [
        {
            "label": "Shout over him",
            "description": "La la la, can't hear you.",
            "critical_success": "You drown him out so well that a passing choir joins in. The stranger gives up, applauds and leaves, spoiler-free.",
            "success": "You sing the whole of a pop song and he leaves, hurt but defeated. The ending stays a mystery.",
            "mild_success": "You hear 'it was the...' and then a bus goes past. You'll never know if it was the butler.",
            "mild_failure": "You shout so loudly you miss a different, useful bit of advice about lottery numbers.",
            "failure": "He just waits for you to run out of breath and whispers it anyway. It's the butler. It's always the butler.",
            "critical_failure": "He writes the culprit on your hand. In pen. You cannot unsee it.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"happiness": "+S", "social": "-XS"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You compare notes, one traveller to another. He spoils the ending and tells you where to find a lost tenner.",
                    "failure": "He recognises you: 'Microwave, wasn't it?' Then, just to be friendly, he spoils the ending of the wrong show.",
                }
            ],
            "label": "Hear him out",
            "description": "Maybe he has news about other things too.",
            "critical_success": "He spoils the ending, then mentions three useful things about next week. You finish the show smug and slightly richer.",
            "success": "He spoils the ending and tells you where to find a lost tenner. It's a fair trade.",
            "mild_success": "He spoils the ending, but it's a dull one. You feel a bit let down for the show.",
            "mild_failure": "He spoils the ending, then says the series is cancelled anyway. You lose your enthusiasm.",
            "failure": "He spoils the ending of the wrong show. You're now confused about two things.",
            "critical_failure": "He spoils the ending of every show you'll ever watch. You can't enjoy a single thing again. Briefly.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "-XS"},
            "critical_failure_effects": {"happiness": -35},
        },
        {
            "label": "Bargain with him",
            "description": "You'll hear the ending after you've watched it.",
            "critical_success": "He agrees, waits patiently and sits beside you on the sofa to watch. You become oddly good friends.",
            "success": "He agrees to meet you after the finale. You have a lovely evening discussing the twist.",
            "mild_success": "He agrees but says he will probably be late. Time travel has a lot of delays.",
            "mild_failure": "He agrees, then tells you he was only joking and gives you a hint. Then another.",
            "failure": "He storms off, offended, and spoils the ending in a letter to your neighbours.",
            "critical_failure": "He is so offended he spoils the next ten shows you'll like, out loud, on a megaphone.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "You've run ten kilometres for a medal. He has a shiny jumpsuit and gets tired fast. You never hear the ending.",
                    "failure": "Ten kilometres of training and he still has you: in the future, everybody's done twenty.",
                }
            ],
            "label": "Run away",
            "description": "Spoiler-free through speed.",
            "critical_success": "You outrun him, a bus and a mild fear of exercise. You feel amazing and finish the show that night.",
            "success": "You lose him in the market. You get home slightly out of breath and perfectly unspoilt.",
            "mild_success": "You get away but you tweak something. You'll probably feel it tomorrow.",
            "mild_failure": "He catches up, but he's out of breath too. He can only gasp 'the... the...' before sitting down.",
            "failure": "He is faster than you. He is, after all, from the future, where trainers are better.",
            "critical_failure": "You run into a lamp post. He politely whispers the ending to you while you lie there.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
