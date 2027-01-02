# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chads_carry_you [gym_chads/carried_to_physio.py]: say_you_re_fine on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows chads_carry_you, when "say_you_re_fine" went badly.

EVENT = {
    "id": "after_chads_carry_you",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "chads_carry_you",
        "option": "say_you_re_fine",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Check-In Rota",
    "description": "You turned down a ride on a door, and the Gym Chads haven't stopped worrying since. This morning a very large man is on your step with a clipboard. It's **his turn to check on you**.",
    "options": [
        {
            "label": "Let him help",
            "description": "Give in to the kindness",
            "critical_success": "He does your shopping, hangs your washing and stretches you like a kind physiotherapist. You feel marvellous.",
            "success": "He carries the heavy things and makes a very good soup.",
            "mild_success": "He's helpful, though he cries at your wallpaper.",
            "mild_failure": "He tries to carry you to the bathroom.",
            "failure": "He fusses so much that you don't get a minute's rest.",
            "critical_failure": "He leans on the banister to tie his shoe. It comes away from the wall.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Show him you're very healthy",
            "key": "show_him_you_re_fit_as_a_fiddle",
            "description": "A quick demonstration",
            "critical_success": "You do ten star jumps and a cartwheel. He bursts into happy tears and tears up the rota.",
            "success": "He's convinced. The rota is closed with a gold star.",
            "mild_success": "He's mostly convinced and will only pop by on Tuesdays.",
            "mild_failure": "You're out of breath after three star jumps. He adds another visit.",
            "failure": "Something clicks. He reaches for the whistle.",
            "critical_failure": "You pull something and four chads arrive with a wardrobe door.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Send him to someone who needs it",
            "description": "There must be a worthier patient",
            "critical_success": "He finds an old man with a fallen fence, fixes it and tells everyone it was your idea.",
            "success": "He walks off happily to help a lady with her bins.",
            "mild_success": "He goes, but says he'll be back once the bins are done.",
            "mild_failure": "He says you're the neediest person on the list.",
            "failure": "He thinks you want him gone, and he looks like he might cry.",
            "critical_failure": "He sobs on your step so loudly that the street comes out to see what you did.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"gym_chads": "+1"},
                "failure": {"gym_chads": "-1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
    ],
}
