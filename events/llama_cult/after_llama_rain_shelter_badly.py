# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_rain_shelter [llama_cult/rain_shelter.py]: borrow_their_umbrella on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_rain_shelter, when "borrow_their_umbrella" went badly.

EVENT = {
    "id": "after_llama_rain_shelter_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_rain_shelter",
        "option": "borrow_their_umbrella",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Umbrella's Family",
    "description": "The **borrowed umbrella** did not go well for either of you. A kindly man in beige calls to say the hall is having a short evening to remember umbrellas that have had a hard time, and you're expected.",
    "options": [
        {
            "label": "Say a few words",
            "description": "Speak for the umbrella",
            "critical_success": "Your modest tribute has them dabbing their eyes. They give you a sturdy umbrella of your very own.",
            "success": "You keep it short and sincere, and are warmly forgiven.",
            "mild_success": "They like it, though you called it 'the stick'.",
            "mild_failure": "You giggle halfway through.",
            "failure": "Your speech is mostly about how wet you got.",
            "critical_failure": "You open an umbrella indoors to show what you mean, and knock over the tea tray.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Bring a replacement",
            "description": "A new one, discreetly beige",
            "critical_success": "You find a shabby secondhand one that they declare perfect. All debts are forgotten.",
            "success": "They accept it, pleased by its plainness.",
            "mild_success": "It's a bit bright, but they'll dull it down.",
            "mild_failure": "It has a little duck handle, which is showing off.",
            "failure": "It costs more than you meant and they're upset for you and at you.",
            "critical_failure": "It's golf-sized and striped. There is a gasp and a leaflet drive.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Send your apologies",
            "description": "Say you're already busy",
            "critical_success": "Your note is so gracious that they hold the evening in your honour and send cake round.",
            "success": "They understand. That's the end of umbrellas.",
            "mild_success": "They save you a seat anyway, and a photo of it arrives.",
            "mild_failure": "They ask what else you are doing, and wait for details.",
            "failure": "They see you at the chip shop at the very hour.",
            "critical_failure": "The whole evening comes to your doorstep, with candles and a brolly.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
