# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_adaptor_plug [travel_mishaps/after_travel_adaptor_plug.py]: tell_them_the_whole_truth on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_adaptor_plug, when "tell_them_the_whole_truth" went well.

EVENT = {
    "id": "then_travel_adaptor_plug",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_adaptor_plug",
        "option": "tell_them_the_whole_truth",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Word for New Guests",
    "description": "**Your honest account of the corridor incident** went down well at the hotel. The manager has written to ask if you'd write the page in the welcome folder headed 'After Midnight'.",
    "options": [
        {
            "label": "Write it honestly",
            "description": "Warn them about everything",
            "critical_success": "Guests adore it, bookings go up and the hotel sends you a very pleasing fee.",
            "success": "A clear, funny page. They print it.",
            "mild_success": "They print it, minus the bit about your pyjamas.",
            "mild_failure": "It runs to the back of the folder and onto the menu.",
            "failure": "They say it'll frighten people.",
            "critical_failure": "They print your first draft, with your notes about the manager.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for a free night",
            "description": "To research it properly",
            "critical_success": "They give you a suite, a breakfast and a socket of your own, and you sleep like royalty.",
            "success": "A comfy night's fieldwork.",
            "mild_success": "They offer the room by the lift.",
            "mild_failure": "They offer a discount on the car park.",
            "failure": "They say you've done enough research.",
            "critical_failure": "You get locked out again, in the same corridor, and it's on the new cameras.",
            "effects": {"stress": "-M"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Politely decline",
            "description": "Let the incident rest",
            "critical_success": "They reply so sweetly, enclosing a box of fancy chocolates, that you feel fondly about the whole affair.",
            "success": "No hard feelings on either side.",
            "mild_success": "They use one of your sentences anyway.",
            "mild_failure": "They ask if it's something they said.",
            "failure": "They write the page themselves, about you.",
            "critical_failure": "The page is now headed with your name.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
