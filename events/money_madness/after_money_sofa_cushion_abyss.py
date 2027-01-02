# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_sofa_cushion_abyss [money_madness/sofa_cushion_abyss.py]: grab_a_handful_and_pull_out on a loss (in 2 to 8 days)
# May book:
#   then_money_sofa_cushion_abyss [money_madness/then_money_sofa_cushion_abyss.py]: leave_it_a_peace_offering on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_sofa_cushion_abyss, when "grab_a_handful_and_pull_out" went badly.

EVENT = {
    "id": "after_money_sofa_cushion_abyss",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_sofa_cushion_abyss",
        "option": "grab_a_handful_and_pull_out",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Sofa Stares Back",
    "description": "You reached into the sofa for a handful of coins and **it went very badly for you**. Since then the sofa has jingled whenever you walk past.",
    "options": [
        {
            "label": "Leave it a peace offering",
            "description": "A shiny coin and a kind word.",
            "critical_success": "In the morning the coin has gone and a fat roll of notes sits on the cushion.",
            "success": "The jingling stops. You sit down without fear.",
            "mild_success": "The jingling turns into a friendly sort of tinkle.",
            "mild_failure": "It takes the coin and keeps jingling.",
            "failure": "It takes the coin, and your remote.",
            "critical_failure": "It takes your whole purse, gently, from your hand.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Go back in with a torch",
            "description": "And oven gloves. You have learned your lesson.",
            "critical_success": "You find a cavern of coppers, fill both pockets and escape unscathed.",
            "success": "You bring up a good scoop of change.",
            "mild_success": "You bring up a few coins and a very old biscuit.",
            "mild_failure": "The torch is taken off you.",
            "failure": "Your arm goes in up to the shoulder and stays stuck till teatime.",
            "critical_failure": "You lose the torch, a shoe and your courage.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Put the sofa outside",
            "description": "With a sign: FREE, BITES.",
            "critical_success": "A collector of difficult furniture pays you a surprising sum and drives it away.",
            "success": "It is gone by lunch, and you sleep soundly.",
            "mild_success": "It goes, but you hear faint jingling from the road all night.",
            "mild_failure": "Nobody wants it, and it rains on it.",
            "failure": "It is back indoors by morning, damp and cross.",
            "critical_failure": "It goes, taking your keys with it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
