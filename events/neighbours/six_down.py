# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_passive_aggressive_notes [neighbours/passive_aggressive_notes.py]: confront_them_in_person on a win (in 5 to 9 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "neighbour_six_down",
    "after": {
        "event": "neighbour_passive_aggressive_notes",
        "option": "confront_them_in_person",
        "outcome": "win",
        "in_days": [5, 9],
    },
    "title": "Six Down, Nine Letters",
    "description": "There's a note on the door. Your heart sinks, and then you read it. **'Six down. Nine letters. \"Someone who turned out better than expected.\" Any ideas? :)'**\n\nIt's from the neighbour with the bins. There's a pencil taped to it.",
    "options": [
        {
            "label": "Go round with the answer",
            "description": "You haven't got one, but you've got biscuits.",
            "conduct": "kind",
            "critical_success": "It's 'NEIGHBOUR', and you both see it at the same moment, and neither of you can speak for a bit. You do the crossword together every Sunday from then on.",
            "success": "It's 'neighbour'. They'd known all along. You stay for tea, and the bins aren't mentioned once.",
            "mild_success": "You don't get it, but you solve four other clues, and get a slice of cake.",
            "mild_failure": "You suggest 'LODGERESS'. They're very kind about it.",
            "failure": "You fill it in, in pen. It's wrong. They say that it doesn't matter, and it does.",
            "critical_failure": "You sit on the crossword. It was the big one, the one for the holidays. A small note is on your door before you're home.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Write 'ME' and send it back",
            "description": "That's two letters, but you're confident.",
            "critical_success": "It comes back framed. 'Close enough. :)' You laugh every time you walk past it.",
            "success": "It comes back with a star sticker on it. It's gold, this time.",
            "mild_success": "It comes back with 'Two letters' written on it, and a smiley face. A real one, you think.",
            "mild_failure": "It comes back with 'Hm'. You think about 'Hm' for days.",
            "failure": "They think it's an answer to a different question. Things are a bit awkward now.",
            "critical_failure": "They've passed it round. The street would like to know who you think you are.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Send one of your own",
            "description": "Seven across: 'Leave me alone, please.' Five letters.",
            "conduct": "selfish",
            "critical_success": "They get it at once: 'PEACE'. They leave you in it, and once a month there's a cake on the step with no note at all.",
            "success": "They solve it, and they respect it. It's a lovely quiet week.",
            "mild_success": "They get it wrong, but they take the hint.",
            "mild_failure": "They ask for another clue. And then another.",
            "failure": "They get it. The curtains close across the road. It's quiet now, but it isn't a nice quiet.",
            "critical_failure": "They print it. It's in the church newsletter, with your name as the person who made the puzzle. People have written in.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
