# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_both_sides [secret_letters/letters_both_sides.py]: any option on a loss (next day)
# May book:
#   letters_bandstand [secret_letters/letters_bandstand.py]: any option on a win (next day), if its conditions hold
#   letters_the_row [secret_letters/letters_the_row.py]: any option on a loss (next day), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, only after the letters got mixed up: each has their
# own letter back. A failure ends it (letters_the_row); a success still
# gets them to letters_bandstand.

EVENT = {
    "id": "letters_wrong_doors",
    "title": "Through the Wrong Doors",
    "description": "You've made a mistake. You can see it from here.\n\nAcross the road {neighbour} is on his step, reading a letter that he seems to know by heart. He ought to. It's his. Next door but one, {baker} has just got to the end of one of her own, and she's gone back to the beginning, slowly, with her glasses on. They're in the same handwriting. It's *yours*.\n\nThey both look up. They look at each other. Then they look at you.",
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
    "after": {
        "event": "letters_both_sides",
        "outcome": "loss",
    },
    "options": [
        {
            "label": "Tell the truth in the road",
            "key": "come_clean_in_the_middle_of_the_road",
            "description": "You're standing there anyway.",
            "conduct": "honest",
            "critical_success": "You tell them, and there's a long silence, and then {baker} laughs. Nobody's ever seen {neighbour} laugh before. It's like a gate. Four o'clock, they say, at the bandstand.",
            "success": "'So it was *her*,' he says. 'So it was *him*,' she says. Nobody's really listening to you any more. Four o'clock, at the bandstand.",
            "mild_success": "You tell them. They're cross with you, which gives them something to share. They'll talk it all over at the bandstand. At four.",
            "mild_failure": "You tell the truth, but the number 9's behind you and nobody can hear. Both doors shut.",
            "failure": "You get as far as 'you see, I'm both of you'. Both doors slam.",
            "critical_failure": "You explain it all, in the road, in the wrong order. By the end, each of them thinks that *you're* in love with them. Both doors slam.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "-letters_lie",
                ],
            },
        },
        {
            "label": "Say it's a school project",
            "description": "'Handwriting. For the community.'",
            "conduct": "shifty",
            "critical_success": "They're so taken with the idea that they ask to do the next bit themselves. It's set for four, at the bandstand. You get a B.",
            "success": "'Then it doesn't mean anything,' says {neighbour}. 'No,' says {baker}. They both look so sorry that they've fixed a meeting at the bandstand by teatime.",
            "mild_success": "They don't believe you, but they'd each like to. They agree to meet at the bandstand to 'discuss the project'.",
            "mild_failure": "They nearly believe it, and it makes them feel so foolish that both doors shut, quietly, which is worse.",
            "failure": "They'd like to see the marks. You haven't got any marks. Both doors shut.",
            "critical_failure": "They ask which school. They ask how old you are. They both know how old you are. Both doors slam.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Run",
            "description": "You're quite near the corner.",
            "critical_success": "You run so fast and so stupidly that they both burst out laughing. That's what did it, they'll say, for years. They're meeting at four.",
            "success": "By the time you peep round the corner they're standing in the road with the letters, comparing. Something's been said about the bandstand.",
            "mild_success": "You run, and with nobody to be cross with they have to talk to each other. They've got as far as 'four o'clock'.",
            "mild_failure": "You run round the block and come out where you started. They've gone in. It's very quiet.",
            "failure": "You get away, and leave them alone with it. When you look back both doors are shut.",
            "critical_failure": "You run straight into the postbox. It's how all this began. Both doors slam while you're still down.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
        },
    ],
}
