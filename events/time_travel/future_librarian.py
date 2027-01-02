# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_overdue_library_book [time_travel/overdue_library_book.py]: return_it_to_the_future on a win (in 4 days)
# --- End of story links ---

# The Librarian From 2193

EVENT = {
    "id": "time_future_librarian",
    "followup_only": True,
    "title": "The Librarian From 2193",
    "description": 'There\'s a loud knock at the door. A woman in a silver cardigan stands on the step, with glasses on a chain and a stamp in her hand that is buzzing with time energy.\n\n"Chrono-Library Enforcement," she says. "About that book. It came back with a creased page. There is a fine."',
    "options": [
        {
            "label": "Argue about the fine",
            "description": "That page was creased when you got it.",
            "critical_success": "You win the argument so thoroughly she cancels the fine and gives you a lifetime library card valid in every century.",
            "success": "She agrees the page was already creased and cancels the fine. She even smiles. A bit.",
            "mild_success": "She halves the fine, which is still more than you've ever spent on a book.",
            "mild_failure": "She stamps your hand with a FINE stamp. It won't wash off. It's in the future tense.",
            "failure": "She shushes you. It's so powerful you can't hear properly for a week.",
            "critical_failure": "She shushes you so hard you stop existing for a moment, and then for ever.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Told 'shush' until they vanished, by a librarian from the future",
        },
        {
            "label": "Pay up and apologise",
            "conduct": "honest",
            "description": "Libraries are important.",
            "critical_success": "She's touched by the apology and lets you off with a warning and a free bookmark that never gets lost.",
            "success": "She accepts the payment and the apology, and recommends you a book. It's excellent.",
            "mild_success": "She takes the money and stamps a warning in your eyebrow. It fades, slowly.",
            "mild_failure": "She takes the money and puts you on a list of 'careless borrowers' in every century.",
            "failure": "She takes the money, then notices your other overdue books. The ones you haven't borrowed yet.",
            "critical_failure": "She takes the money and your whole bookshelf, as evidence.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "money": "-S"},
        },
        {
            "label": "Offer to volunteer",
            "description": "Work off the fine shelving books.",
            "critical_success": "You're brilliant at it. She takes you on a tour of the library at the end of time and you come home very wise.",
            "success": "You spend an afternoon shelving books in 2193. Everything's very clean and you learn a lot.",
            "mild_success": "You shelve books for a day, though some of the shelves are in different decades.",
            "mild_failure": "You shelve a book in the wrong century and start a small war. It's sorted out quickly.",
            "failure": "You get lost among the bookshelves for three days. You come back with a beard, whatever your gender.",
            "critical_failure": "You're made Head of Late Returns, a job that lasts 400 years. You're excused, eventually.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"intelligence": "+L", "social": "+S"},
        },
        {
            "label": "Shut the door",
            "description": "Nobody can prove anything.",
            "critical_success": "She sighs, leaves a sticky note saying 'See you in 2193' and vanishes. You'll be long gone by then.",
            "success": "She knocks once more, then leaves. The fine seems to have gone with her.",
            "mild_success": "She leaves with the coins from your hall table, and a note on the door says the fine doubles every century.",
            "mild_failure": "She comes in through the letterbox, somehow, and stamps your hand on the way past.",
            "failure": "She stands outside shushing at your window all night. You don't sleep.",
            "critical_failure": "She closes your library card, and every library card in your family, going back in time.",
            "checks": {"stress": -1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-S"},
        },
    ],
}
