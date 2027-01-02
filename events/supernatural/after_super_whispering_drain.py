# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_whispering_drain [supernatural/whispering_drain.py]: ask_it_to_be_a_bit_quieter_at_night on a loss (in 2 to 8 days)
# May book:
#   then_super_whispering_drain [supernatural/then_super_whispering_drain.py]: call_a_plumber on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_whispering_drain, when "ask_it_to_be_a_bit_quieter_at_night" went badly.

EVENT = {
    "id": "after_super_whispering_drain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_whispering_drain",
        "option": "ask_it_to_be_a_bit_quieter_at_night",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Drain Would Like a Word",
    "description": "**You asked the kitchen drain to keep it down, and it has taken that personally.** The bath, the washbasin and the gutter are now all gurgling about your manners.",
    "options": [
        {
            "label": "Make it a proper apology",
            "description": "Lean right over the sink.",
            "critical_success": "The drain is so moved that it gives you a splendid bit of advice and then sleeps for a week.",
            "success": "A long happy gurgle. Peace returns to the pipes.",
            "mild_success": "The kitchen forgives you. The bath is still thinking.",
            "mild_failure": "It says it'll think about it, loudly.",
            "failure": "It wants the apology again with more feeling, at midnight.",
            "critical_failure": "It blows the washing-up water straight back up your sleeve.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Call a plumber",
            "description": "A professional ear.",
            "critical_success": "The plumber has a quiet word in fluent drain, charges nothing and leaves whistling.",
            "success": "The plumber tightens something and the grumbling stops. It costs a bit.",
            "mild_success": "The plumber fixes the bath and takes the drain's side about you.",
            "mild_failure": "The plumber listens for an hour, nods and sends a bill.",
            "failure": "The plumber makes it worse and bills you for the extra words.",
            "critical_failure": "The pipes burst into a chorus and then simply burst.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Sleep with earplugs",
            "description": "You can sulk too.",
            "critical_success": "You sleep magnificently, and by morning the drain has got bored.",
            "success": "A good night's sleep. Whatever it said, you missed it.",
            "mild_success": "The earplugs work until one falls out at a very bad moment.",
            "mild_failure": "You can feel the gurgling through the pillow.",
            "failure": "You oversleep and the sink has flooded with its opinions.",
            "critical_failure": "One earplug goes down the drain, which regards it as a gift and wants more.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
