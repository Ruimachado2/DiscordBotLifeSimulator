# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_parents_race [sports_and_competitions/parents_race.py]: run_it_properly on a win (in 2 to 8 days)
# May book:
#   then_sport_parents_race [sports_and_competitions/then_sport_parents_race.py]: run_the_last_leg on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows sport_parents_race, when "run_it_properly" went well.

EVENT = {
    "id": "after_sport_parents_race",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_parents_race",
        "option": "run_it_properly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The School Wants Its Runner",
    "description": "**You took the parents' race very seriously**, and the primary school has not forgotten. The headteacher is at your door with a whistle and a hopeful face: the next village has challenged the grown-ups to a relay.",
    "options": [
        {
            "label": "Run the last leg",
            "description": "Win, or pull a muscle.",
            "critical_success": "You take the baton last and finish first. The other village asks for a recount of your legs.",
            "success": "You win the race by one step, and the headteacher cries into the register.",
            "mild_success": "You cross the line level with their runner, then fall into the long-jump pit.",
            "mild_failure": "You drop the baton, pick it up and finish a close, muttering second.",
            "failure": "Your legs remember the last race and refuse. You walk the final bend to sympathetic clapping.",
            "critical_failure": "You run the wrong way with enormous speed and hand the baton to their team.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Coach the other grown-ups",
            "description": "Somebody has to hold the clipboard.",
            "critical_success": "Your team of puffing adults wins easily, and they make you a paper crown.",
            "success": "Your baton drill works beautifully. Everyone passes it to the right person.",
            "mild_success": "They win one heat and lose the other, and blame you for both halves equally.",
            "mild_failure": "Your grown-ups listen politely and then do what they were going to do anyway.",
            "failure": "Two of your runners collide during the warm-up. You did say 'closer'.",
            "critical_failure": "You blow the whistle so hard that the whole team sets off to lunch.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Stop while you're winning",
            "key": "quit_while_you_re_ahead",
            "description": "A champion chooses their moment.",
            "critical_success": "You announce your retirement, and the school names a small bench in your honour.",
            "success": "You stop politely and enjoy the relay with a slice of cake.",
            "mild_success": "They accept, but the man in running shoes says 'thought so' as you go.",
            "mild_failure": "You say no and spend the afternoon wishing you'd said yes.",
            "failure": "The children look so disappointed that you feel it in your knees.",
            "critical_failure": "Your refusal is read out in assembly, under the heading 'Giving Up'.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
