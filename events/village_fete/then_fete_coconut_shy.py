# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fete_coconut_shy [village_fete/after_fete_coconut_shy.py]: take_the_coconut_and_go on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_fete_coconut_shy, when "take_the_coconut_and_go" went badly.

EVENT = {
    "id": "then_fete_coconut_shy",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fete_coconut_shy",
        "option": "take_the_coconut_and_go",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Cake to Say Sorry",
    "description": "**That coconut brought you nothing but trouble.** The stallholder is very embarrassed and has entered the two of you in the village baking show, to prove that something good can come of his coconuts.",
    "options": [
        {
            "label": "Bake the cake",
            "description": "He breaks eggs, you mix",
            "critical_success": "It takes first prize, the prize money is yours and he weeps into the icing.",
            "success": "A very respectable sponge.",
            "mild_success": "It tastes good, but leans a bit.",
            "mild_failure": "He leaves a bit of husk in.",
            "failure": "The cake sinks flat in the middle.",
            "critical_failure": "The judge breaks a tooth and you're sent the dentist's bill.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-XS", "stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make him do it",
            "description": "You'll supervise",
            "critical_success": "He turns out to be a born baker and gives up his coconut stall for ever, with endless slices for you.",
            "success": "He makes a decent macaroon and feels much better.",
            "mild_success": "He makes something. It's round.",
            "mild_failure": "He asks you every step.",
            "failure": "He sets the oven gloves smoking.",
            "critical_failure": "He glues the layers together.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Withdraw from the show",
            "description": "No more coconuts",
            "critical_success": "He understands, and says sorry by giving you the money he won on a friendly bet.",
            "success": "He nods and goes off to bake alone.",
            "mild_success": "He goes, but leaves a macaroon.",
            "mild_failure": "He looks at you like a sad puppy.",
            "failure": "The committee has already printed your name.",
            "critical_failure": "He enters a coconut with your face on it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
