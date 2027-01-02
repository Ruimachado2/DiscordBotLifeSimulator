# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_bandstand [secret_letters/letters_bandstand.py]: any option on a win (in 3 to 6 days)
#   letters_the_row [secret_letters/letters_the_row.py]: any option on a win (in 3 to 6 days)
# --- End of story links ---

# Dear Mr Pemberton, the end: they've found each other.
# street_romance is set whatever happens.

EVENT = {
    "id": "letters_thursdays",
    "title": "Thursdays",
    "description": "It's Thursday. At seven o'clock {neighbour} comes out of his front door, checks his watch, crosses the road in eleven steps and knocks at number 14.\n\n{baker} says 'You again' and lets him in.\n\nYou can tell that it's going to be every week. Nobody in the street has said a word about it, which has never happened before. Tonight there's a note on your mat. It's in two sorts of handwriting, and neither of them's yours.",
    "followup_only": True,
    "faction": "neighbours",
    "conditions": {
        "cast": {
            "baker": "met",
            "neighbour": "met",
        },
        "not_happened": [
            {
                "event": "war_hostage",
                "within_days": 3,
            },
        ],
    },
    "after": [
        {
            "event": "letters_bandstand",
            "outcome": "win",
            "in_days": [
                3,
                6,
            ],
        },
        {
            "event": "letters_the_row",
            "outcome": "win",
            "in_days": [
                3,
                6,
            ],
        },
    ],
    "sets": {
        "flags": [
            "street_romance",
            "-letters_lie",
        ],
    },
    "options": [
        {
            "label": "Go over for supper",
            "description": "'Seven sharp,' says his part of the note. 'Whenever,' says hers.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "letters_doreen_asks",
                                "option": "make_her_sound_more_exciting",
                            },
                        ],
                    },
                    "critical_success": "They raise their glasses 'to the author'. {baker} has framed the first letter. She's hung it over the bread bin, yacht and all.",
                },
            ],
            "critical_success": "They raise their glasses 'to the author'. {baker} has framed the first letter. She's hung it over the bread bin, trellis and all.",
            "success": "He's brought his binoculars, and they take turns, and tell you who's up to what. You haven't laughed so much for years.",
            "mild_success": "There's pie. There's a timetable for the pie. It's a nice evening.",
            "mild_failure": "They bicker about the potatoes all evening and forget that you're there. It's lovely, but you're hungry.",
            "failure": "You knock over the gravy. It goes across the table in eleven places. He measures it.",
            "critical_failure": "You arrive at a quarter past, so as to please them both. You've pleased neither. You've united them again, though.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "baker": "+1",
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Ask for your pen back",
            "description": "It was a good pen.",
            "critical_success": "He's had it engraved. It just says 'Noted', with the date.",
            "success": "{baker} gives it back wrapped in the last page of the last letter. You weren't meant to see that. You're glad you did.",
            "mild_success": "You get it back with a scone. That seems fair.",
            "mild_failure": "You get it back, and it's run out. You know exactly what it ran out on.",
            "failure": "He's written it down as his. You can complain, but there are a lot of forms.",
            "critical_failure": "They've still got it. They're writing to the council with it, about you.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Offer to write the speech",
            "description": "You never know.",
            "critical_success": "They've already written one. It's to thank you. They read a line each, and there isn't a hedge in it.",
            "success": "They laugh. Then he asks, casually, how long it'd take you.",
            "mild_success": "'Keep it short,' he says. 'Keep it kind,' says {baker}. 'Keep it,' they both say, 'for now.'",
            "mild_failure": "They say 'we'll see', and look in different directions for the rest of the evening.",
            "failure": "They say that they've had quite enough of your writing, thank you.",
            "critical_failure": "'*What* speech?' they both say. The scone's taken out of your hand.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-XS",
            },
        },
        {
            "label": "Leave them to it",
            "description": "There's a light on at number 14. That's plenty.",
            "critical_success": "There's a letter on the mat in the morning, addressed to you. It's anonymous. It's got flour in the fold *and* the time in the corner.",
            "success": "You stand at the window for a bit. For once he isn't at his.",
            "mild_success": "You draw the curtains. It's been a good week's work, and nobody else will ever know.",
            "mild_failure": "You leave them to it, and go to bed wondering who *does* put the milk in first.",
            "failure": "You leave them to it. You'd quite like somebody to write to you.",
            "critical_failure": "You leave them to it, and walk into the postbox.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
