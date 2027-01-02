# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   radio_guest_slot [local_radio/guest_slot.py]: talk_until_he_s_back on a win (in 2 days)
# --- End of story links ---

# Dead Air

EVENT = {
    "id": "radio_dead_air",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Dead Air",
    "description": "You've come to drop off a lost glove at Puddle FM. The presenter has locked himself in the loo, the record has finished and the little red light is on.",
    "options": [
        {
            "label": "Talk until he's back",
            "description": "Fill the silence.",
            "critical_success": "You talk for two glorious hours about your breakfast. Listening figures triple, to nine.",
            "success": "You're a natural. He stands in the doorway, too impressed to interrupt.",
            "mild_success": "You manage four minutes, mostly on the weather you can see.",
            "mild_failure": "You read out the fire notice twice.",
            "failure": "You freeze and breathe very loudly into the microphone.",
            "critical_failure": "You say what you think of the town, at length, believing the light means off.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
                "rep": {
                    "neighbours": "-2",
                },
            },
        },
        {
            "label": "Press the nearest button",
            "description": "One of them must play music.",
            "critical_success": "You press the lucky button: a perfect song, in time for the news. The station pays you for saving the show.",
            "success": "A record starts. Crisis over.",
            "mild_success": "It's the jingle for a closed garden centre, on a loop.",
            "mild_failure": "It's the sound of a cow. Just the one, repeatedly.",
            "failure": "You take the station off air until teatime.",
            "critical_failure": "You set off the emergency broadcast. The town hides under tables.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Fetch him a crowbar",
            "description": "Free the man.",
            "critical_success": "He bursts out, hugs you and names you Friend of the Station, with biscuits.",
            "success": "Door open, show saved. He thanks you on air.",
            "mild_success": "He gets out, eventually, without his dignity.",
            "mild_failure": "You break the handle off. He now lives there.",
            "failure": "You lock yourself in with him.",
            "critical_failure": "The crowbar goes through the wall into the carpet shop, and you have to pay for the damage.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
    ],
}
