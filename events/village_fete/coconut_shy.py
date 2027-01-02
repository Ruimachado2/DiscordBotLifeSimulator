# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fete_coconut_shy [village_fete/after_fete_coconut_shy.py]: inspect_the_posts on a win (in 2 to 8 days)
#   after_fete_coconut_shy_badly [village_fete/after_fete_coconut_shy_badly.py]: inspect_the_posts on a loss (in 2 to 8 days)
# --- End of story links ---

# The Coconuts That Would Not Fall

EVENT = {
    "id": "fete_coconut_shy",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Coconuts That Would Not Fall",
    "description": "Three hairy coconuts sit on three posts, and nobody has knocked one off all afternoon. The stallholder swears they're perfectly loose and won't look you in the eye.",
    "options": [
        {
            "label": "Throw with all your might",
            "description": "Power solves most things.",
            "critical_success": "All three go flying. The stallholder removes his cap, and you're given the coconuts and a standing ovation.",
            "success": "Crack! Down goes a coconut, and it's yours.",
            "mild_success": "You just touch one. It wobbles, thinks about it and gives you half marks in the form of a lolly.",
            "mild_failure": "You miss everything but the backdrop, which now has a hole in it.",
            "failure": "Something in your shoulder goes twang. The coconuts are unmoved.",
            "critical_failure": "The ball rebounds off the coconut and breaks a stack of teacups next door.",
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym", "gym_regular"]},
                    "success": "Those gym mornings pay off. Crack! Down goes a coconut, glue or no glue.",
                    "failure": "'Warm up first,' Winston always says. Your shoulder goes twang and the coconuts are unmoved.",
                }
            ],
        },
        {
            "label": "Inspect the posts",
            "description": "Something isn't right here.",
            "critical_success": "You find glue, three nails and a signed confession. The stallholder pays you well to keep quiet.",
            "success": "You prove the coconuts are glued on. The crowd cheers and everyone gets their go back.",
            "mild_success": "You find one nail. He says it's there to hold things up and hands you a coconut to stop you talking.",
            "mild_failure": "You lean on a post and it holds. It holds rather too well, in fact, and your sleeve sticks to it.",
            "failure": "You're accused of cheating with the coconuts and marched off the stall.",
            "critical_failure": "You pull out a post to inspect it. It was the one holding up the whole stall, including the sack of spare coconuts, all of which land on you in order.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "deadly": "Buried under a coconut shy",
        },
        {
            "label": "Stare the coconut down",
            "description": "Break its spirit.",
            "critical_success": "The coconut rolls off of its own accord. Nobody speaks. You will be talked about for years.",
            "success": "After a full minute it topples. The crowd agrees that this counts.",
            "mild_success": "It shifts a quarter of an inch. You know, and it knows.",
            "mild_failure": "You blink first.",
            "failure": "You're still staring when they start taking the marquee down around you.",
            "critical_failure": "The coconut wins. You see its little face every time you shut your eyes.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "checks": {"stress": -1},
            "conditions": {"personality": {"curious": {"min": 1}}},
        },
        {
            "label": "Cheer on the next child",
            "description": "Be the bigger person.",
            "critical_success": "Your cheering is so good the child knocks down all three and shares the glory with you.",
            "success": "The child hits one and gives you a delighted, sticky high five.",
            "mild_success": "The child misses but has a lovely time, and so, mostly, do you.",
            "mild_failure": "Your cheering puts the child off. The child looks ready to cry.",
            "failure": "The child's ball hits you in the knee.",
            "critical_failure": "You cheer so loudly the child bursts into tears, and a ring of parents closes in.",
            "effects": {"social": "+S"},
            "checks": {"social": 1},
            "difficulty": "easy",
        },
    ],
}
