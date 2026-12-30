# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_play_director_tantrum [amateur_dramatics/after_play_director_tantrum.py]: credit_the_whole_cast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_play_director_tantrum, when "credit_the_whole_cast" went well.

EVENT = {
    "id": "then_play_director_tantrum",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_play_director_tantrum",
        "option": "credit_the_whole_cast",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Opening Night",
    "description": "You **gave the cast the credit** in the parish newsletter, and they've been saving something up. It's opening night, the hall is full, and they want you to take the very first bow.",
    "options": [
        {
            "label": "Take the bow",
            "description": "Just this once.",
            "critical_success": "The hall stands. You're handed flowers as wide as a door and the run sells out to the last night.",
            "success": "A warm, long cheer. You'll remember it.",
            "mild_success": "A lovely bow, slightly after the curtain has started to drop.",
            "mild_failure": "The curtain comes down on your head.",
            "failure": "You bow too deeply and can't get up.",
            "critical_failure": "You step back to wave and take the scenery with you.",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Drag them all on",
            "description": "Nobody bows alone.",
            "critical_success": "Forty feet of linked hands and a parrot. There isn't a dry eye. The whole company declares you theirs for ever.",
            "success": "Everyone bows together, and it's the best moment of the show.",
            "mild_success": "They all come on, in no particular order.",
            "mild_failure": "The stage is too small and the prompter falls off the end.",
            "failure": "They squabble over who stands in the middle.",
            "critical_failure": "The line bows as one and the floorboards give way.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Watch from the wings",
            "description": "Your work is done.",
            "critical_success": "The play is flawless. Afterwards you find a little medal made of foil pinned to your coat.",
            "success": "You watch it all go right and feel quietly enormous.",
            "mild_success": "It goes well, from what you can see past a ladder.",
            "mild_failure": "They wait for you and the applause runs out.",
            "failure": "You lean on the light switch.",
            "critical_failure": "You're locked in the wings until morning.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
