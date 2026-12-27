# The nosy neighbour starts a committee about the new monster on the street.

EVENT = {
    "id": "reaction_neighbour_watch_committee",
    "reaction": "form",
    "followup_only": True,
    "conditions": {"cast": {"neighbour": "met"}, "form": ["werewolf", "vampire", "zombie"]},
    "title": "The Neighbourhood Watch",
    "description": (
        "A leaflet comes through your door: 'EMERGENCY RESIDENTS' MEETING. "
        "Agenda item 1: THE THING AT NUMBER 12.'\n\n"
        "You live at number 12. The leaflet is signed by {neighbour}, with a little drawing of a pitchfork."
    ),
    "options": [
        {
            "label": "Go to the meeting and charm them",
            "description": "Bring biscuits. Don't eat anyone.",
            "critical_success": "You give a speech so moving that the residents vote to make you chair of the committee. {neighbour}'s first motion as minutes secretary is to apologise.",
            "success": "The residents decide you're 'a bit different but very polite'. The pitchforks go back in the shed.",
            "mild_success": "Half the room likes you, half want you gone. They agree to 'keep an eye on it'.",
            "mild_failure": "You're nervous and it shows (your teeth, your claws, a bit of your ear). The meeting goes quiet.",
            "failure": "The biscuits were a mistake: they think you're trying to fatten them up. The meeting votes against you.",
            "critical_failure": "Something comes over you mid-speech. The meeting ends in a stampede. {neighbour} is thrilled.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "standing": {
                "critical_failure": {"neighbours": "-2"},
                "critical_success": {"neighbours": "+2"},
            },
            "sets": {"cast": {"neighbour": "+2"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 2,
                            },
                        },
                    },
                    "success": "{neighbour} stands up first and says you once took in a parcel. The pitchforks go back in the shed.",
                    "mild_success": "{neighbour} speaks up for you, a bit. The vote is narrow.",
                },
            ],
        },
        {
            "label": "Keep your curtains shut and wait",
            "description": "Committees always fizzle out.",
            "critical_success": "The committee falls apart in a row about parking. Nobody mentions you again.",
            "success": "After two meetings, people lose interest. The leaflets stop.",
            "mild_success": "It fizzles, slowly. Somebody still crosses the road when they see you.",
            "mild_failure": "The committee gets a logo. And a website. You're on the website.",
            "failure": "The committee starts night patrols. They walk past your house with torches every hour.",
            "critical_failure": "The committee gets a grant from the council. They spend it on floodlights pointed at your house.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Turn up at {neighbour}'s window at midnight",
            "description": "Give them something to have a meeting about.",
            "critical_success": "One tap on the glass and {neighbour} faints. When they come round they cancel the committee and move their bedroom to the back of the house.",
            "success": "{neighbour} gets the message. The meeting is 'postponed indefinitely'.",
            "mild_success": "{neighbour} screams, but tells nobody, out of pride. It's a draw.",
            "mild_failure": "{neighbour} was waiting up with a camera. The photo goes on the next leaflet.",
            "failure": "You tap on the wrong window. A pensioner calls the police. The committee doubles in size.",
            "critical_failure": "{neighbour} was waiting with a hose. You're soaked, and on video, and the meeting is now a rally.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-M"},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
    ],
}
