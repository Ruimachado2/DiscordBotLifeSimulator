# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_the_sock [humble_ascent/ascent_the_sock.py]: any option (in 1 to 2 days)
# Always books:
#   ascent_ascent_night [humble_ascent/ascent_ascent_night.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part six: the secret is out.

EVENT = {
    "id": "ascent_the_great_disagreement",
    "title": "The Great Disagreement",
    "description": "The secret of the sock is out. The hall has split down the middle, very politely, with cushions.\n\nOne side says ring the bell properly and call the Greater Llama. The other says there isn't one, and it's rude to shout for people who don't exist. Both sides look at you.",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "ascent_the_sock", "in_days": [1, 2]}],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Make everyone a cup of hot water",
            "description": "No side is taken while drinking.",
            "conduct": "kind",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["ascent_trusted"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_blabbed"]},
                    "success": "It's the least you can do, having let it out. The cups go round and both sides decide you're a sensible sort.",
                },
                {
                    "conditions": {"flags": ["ascent_sore"]},
                    "success": "Even Sister Ottoline takes a cup, eventually. Both sides decide you're a sensible sort.",
                },
            ],
            "critical_success": "Forty cups, all exactly lukewarm. Both sides agree they haven't been looked after like this in years.",
            "success": "The cups go round and everyone calms down. Both sides decide you're a sensible sort.",
            "mild_success": "It helps, until the cups run out. Most of them still think well of you.",
            "mild_failure": "You serve one side first. That side's lovely about it.",
            "failure": "You make it too hot. The argument carries on, with blowing.",
            "critical_failure": "You use a teabag. Now there are three sides, and one is against you.",
        },
        {
            "label": "Speak up for quiet thought",
            "description": "A very long, very dull speech.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["ascent_trusted"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_unremarkable"]},
                    "success": "You use your Trial voice, the dull one. Both sides are soothed nearly to sleep and agree to let you help decide.",
                },
                {
                    "conditions": {"flags": ["ascent_secret"]},
                    "success": "The elder whose sock it is stands up beside you. That settles them, and they agree to trust your judgement.",
                },
            ],
            "critical_success": "Your speech is so wise and so boring that both sides embrace. They'll do whatever you think best.",
            "success": "You say 'there's no hurry' for half an hour. They agree, and trust you to help decide.",
            "mild_success": "They stop arguing, mostly to stop you talking. It counts.",
            "mild_failure": "Each side thinks you're on the other.",
            "failure": "You lose your place, and both sides start up again, louder.",
            "critical_failure": "You accidentally say 'Greater Llama' in capitals. Cushions are thrown, gently.",
        },
        {
            "label": "Join the Ringers",
            "description": "Ring it. See what comes.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "critical_success": "You lead the chant so calmly that the Ringers make you a small placard.",
            "success": "An exciting but very quiet afternoon. The other side looks at you with sadness.",
            "mild_success": "You hold a placard, at a modest height.",
            "mild_failure": "Your placard has no writing on it, so both sides claim it.",
            "failure": "A cushion meant for someone else catches you in the ear.",
            "critical_failure": "You shout. Both sides stop to be disappointed in you together.",
        },
        {
            "label": "Take Bartholomew out of it",
            "description": "He hates raised voices, however slightly raised.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_friend"]},
                    "success": "He comes very gently, remembering your night together. The hall is so touched that it forgets to argue.",
                },
                {
                    "conditions": {"flags": ["ascent_grudge"]},
                    "success": "He comes, slowly, still not over your night together. But he comes, and you both miss the row.",
                },
            ],
            "critical_success": "You walk him round the garden until the shouting stops. It's the best hour of the week.",
            "success": "You both miss the whole row, and feel marvellous for it.",
            "mild_success": "You get him as far as the porch.",
            "mild_failure": "He won't go without his cushion, which is being sat on by the other side.",
            "failure": "He sits in the middle of the aisle and both sides blame you.",
            "critical_failure": "He joins in. Nobody knows which side, but he spits at you.",
        },
    ],
}
