# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_proposal [relationships/the_proposal.py]: not_yet on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rel_proposal, when "not_yet" went well.

EVENT = {
    "id": "after_rel_proposal",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_proposal",
        "option": "not_yet",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": "dating"},
    "title": "The Jeweller Has Noticed",
    "description": "Since you decided it was **not time to propose**, you've walked past the jeweller's without stopping. Today the jeweller runs out into the street in his slippers, holding a velvet cushion, to ask if it was something he said.",
    "options": [
        {
            "label": "Reassure him",
            "description": "It's not him, it's you.",
            "critical_success": "He's so relieved he polishes everything you're wearing and gives you a little silver spoon.",
            "success": "He dabs his eyes and offers you a custard cream.",
            "mild_success": "He accepts it, bravely, and goes back in.",
            "mild_failure": "He takes it as a challenge and starts showing you brooches.",
            "failure": "He cries on your shoulder about the whole trade.",
            "critical_failure": "He cries so loudly that the whole street thinks you've turned him down.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Buy something small for yourself",
            "description": "A treat with no questions attached.",
            "critical_success": "You find a perfect little badge that turns out to be worth far more than you paid.",
            "success": "You treat yourself and feel marvellous.",
            "mild_success": "It's a nice keyring, at a nice keyring price.",
            "mild_failure": "You come out with a tiny silver egg cup you didn't want.",
            "failure": "It turns your finger green.",
            "critical_failure": "You knock over a display of carriage clocks and buy all of them.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": -250,
            },
        },
        {
            "label": "Pretend you're somebody else",
            "description": "Put your collar up and keep walking.",
            "critical_success": "He apologises and gives the 'stranger' a free umbrella.",
            "success": "He stares, shrugs and goes back indoors.",
            "mild_success": "He isn't fooled, but he's too polite to say.",
            "mild_failure": "He follows you to the bus stop, still holding the cushion.",
            "failure": "He calls your name, and you answer.",
            "critical_failure": "You walk into the sign outside his shop and have to be woken up with a fan made from a catalogue.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "conduct": "shifty",
        },
    ],
}
