# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_shed_nightclub [neighbours/shed_nightclub.py]: become_the_dj on a win (in 5 to 12 days)
# --- End of story links ---

# Follows a good DJ set at Mr Huxley's shed.

EVENT = {
    "id": "neighbour_molar_presents",
    "stages": ["teen", "young_adult"],
    "once": True,
    "title": "MOLAR Presents",
    "after": {
        "event": "neighbour_shed_nightclub",
        "option": "become_the_dj",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "description": "Mr Huxley has printed posters. They have your face on, taken over the fence without asking, and the words 'BY POPULAR DEMAND'. Your one set in his shed has become the talk of the street, and Mrs Huxley is selling tickets.",
    "options": [
        {
            "label": "Play the headline set",
            "description": "Give them what they came for.",
            "critical_success": "The shed lifts very slightly off its base. A real promoter, somebody's uncle, books you there and then.",
            "success": "A storming set. Mr Huxley cries and pays you in a jam jar of coins.",
            "mild_success": "They dance to most of it. The shanty goes down better than expected.",
            "mild_failure": "It's the same playlist as last time and somebody points it out.",
            "failure": "The bike-lamp strobe dies, and so does the mood.",
            "critical_failure": "Your laptop updates for two hours in front of a paying crowd.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask for a cut of the door",
            "description": "Business is business.",
            "critical_success": "You negotiate half, plus free fillings for life.",
            "success": "A fair share. Mrs Huxley respects you for asking.",
            "mild_success": "You get a third and a toothbrush.",
            "mild_failure": "Mrs Huxley has a spreadsheet and you do not.",
            "failure": "You are replaced by a man with a harmonica.",
            "critical_failure": "They charge you for the face on the posters.",
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Pull the plug and have a quiet one",
            "description": "Cocoa in the shed instead.",
            "critical_success": "Half a dozen neighbours sit on beanbags talking until late. It's the best night MOLAR has ever had.",
            "success": "A gentle evening. Mr Huxley admits his ears needed it.",
            "mild_success": "Quiet, pleasant, and somebody brought a jigsaw.",
            "mild_failure": "The crowd want refunds.",
            "failure": "A chant of 'boring' goes up. It carries to your bedroom window for hours.",
            "critical_failure": "Mr Huxley never forgives you, and he is still your dentist.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
