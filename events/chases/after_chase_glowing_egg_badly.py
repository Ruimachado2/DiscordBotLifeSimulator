# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_glowing_egg [chases/glowing_egg.py]: tell_the_farmer on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows chase_glowing_egg, when "tell_the_farmer" went badly.

EVENT = {
    "id": "after_chase_glowing_egg_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "chase_glowing_egg",
        "option": "tell_the_farmer",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Working It Off",
    "description": "Telling the farmer about that golden egg only made her angry with you. She now says you can **make it up to her** with a morning's work, with the enormous hen watching you.",
    "options": [
        {
            "label": "Clean the henhouse",
            "key": "muck_out_the_henhouse",
            "description": "Hold your nose",
            "critical_success": "You do it so well that she apologises, pays you a proper wage and throws in a dozen eggs.",
            "success": "Honest work. She makes a pleased noise and pays a little.",
            "mild_success": "She calls it 'nearly clean'.",
            "mild_failure": "The hen supervises and finds fault.",
            "failure": "You slip and wear the job home.",
            "critical_failure": "You let every hen out, and the round-up costs you the day and a fence panel.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Make friends with Bertha",
            "description": "Speak softly, bring corn",
            "critical_success": "She lays an egg in your lap. The farmer is stunned and lets you keep what it fetches.",
            "success": "Bertha tolerates you. From her, that's love.",
            "mild_success": "She takes the corn and keeps watching.",
            "mild_failure": "She takes the corn, the bag and your glove.",
            "failure": "She sits on you until lunch.",
            "critical_failure": "She chases you up a tree and the farmer charges you for the trampled lettuces.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": 15},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Explain once more",
            "description": "Slowly, with drawings",
            "critical_success": "Your drawings are so clear that she sees it all, apologises and sends you home with a ham.",
            "success": "She finally believes you. Handshake and tea.",
            "mild_success": "She half believes you, which halves the chores.",
            "mild_failure": "She thinks your drawing is a confession.",
            "failure": "She picks up the broom again.",
            "critical_failure": "She pins your drawing in the village shop under 'WANTED'.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
    ],
}
