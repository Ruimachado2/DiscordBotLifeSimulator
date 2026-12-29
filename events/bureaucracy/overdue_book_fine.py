# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hedge_librarian [bureaucracy/hedge_librarian.py]: ignore_the_letter on a loss (in 2 to 6 days)
#   hedge_missing_page [bureaucracy/hedge_missing_page.py]: find_the_book on mild success (in 2 to 6 days)
# --- End of story links ---

# The Book from 1994

EVENT = {
    "id": "admin_overdue_book_fine",
    # Drawn often: several stories branch from it.
    "weight": 10,
    "title": "The Book from 1994",
    "description": (
        "A letter from the library arrives, printed on paper so old it "
        "crackles. You have an overdue book, 'Advanced Hedge Law', due "
        "back on the third of March 1994.\n\n"
        "The fine, with compound interest, is the price of a small car. "
        "The librarian says you can speak to a 'fines panel'. There are "
        "no windows in the room where it sits."
    ),
    "options": [
        {
            "label": "Plead your case",
            "description": "It was a very long time ago.",
            "critical_success": "The panel is moved to tears by your honesty and not only wipes the fine but gives you a lifetime of free borrowing.",
            "success": "The panel forgives most of the fine, with a stern warning about hedges.",
            "mild_success": "They halve the fine and give you a bookmark as a sign of goodwill.",
            "mild_failure": "The panel pretends to think about it and then adds a late fee for the hearing.",
            "failure": "The panel finds it 'hard to believe' that the book was borrowed in good faith.",
            "critical_failure": "Your plea is read aloud as an example of what not to do, and a poster is made.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Pay the fine",
            "description": "Get it over with.",
            "critical_success": "The cashier is so impressed that she knocks off a zero and thanks you for your honesty.",
            "success": "You hand over a lot of money. The librarian stamps your hand with a flourish. It feels almost joyful.",
            "mild_success": "You pay a large sum and are given a receipt the length of your arm.",
            "mild_failure": "You pay up and discover you owe a second fine for a different book called 'Moderate Hedge Law'.",
            "failure": "The card machine charges you twice and refuses to say why.",
            "critical_failure": "You pay and then the librarian finds a missing page and adds a new fee.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-M"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Find the book",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "ambush_librarians"}]},
                    "success": "It's under the spare bed, where you have checked nightly since the soft shoes came. You return it very quietly and the fine is waived.",
                    "failure": "You search for hours. Somewhere outside, you're almost sure, a floorboard does not creak.",
                }
            ],
            "description": "It's got to be in the loft.",
            "critical_success": "You find the book in a box of old cassettes and it turns out to be rather good. You also find a tenner.",
            "success": "It's under the spare bed. You return it with a shy smile and the fine is waived.",
            "mild_success": "You find it behind the wardrobe, with a page missing. You pay a small fee.",
            "mild_failure": "You find a different overdue book. It is called 'Advanced Hedge Law, Part Two'.",
            "failure": "You search for hours and find nothing but cobwebs and a sock you thought was gone.",
            "critical_failure": "You fall through the loft hatch with a box of old VHS tapes and a bruised pride.",
            "checks": {"fitness": 1, "intelligence": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+S", "money": "+XS"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Ignore the letter",
            "description": "It has waited this long.",
            "critical_success": "Nothing happens. Nothing ever happens. The library quietly closes your file and the letters stop.",
            "success": "The letters stop coming after a month. You feel oddly free.",
            "mild_success": "The letters keep coming, though they get shorter.",
            "mild_failure": "The letters keep coming and now include a photo of the book's cover.",
            "failure": "A tiny, polite librarian turns up at your door and waits in the garden.",
            "critical_failure": "The librarian turns up with a clipboard and a van and stays for tea. Awkward is a word.",
            "checks": {"stress": -1},
            "effects": {"stress": "+XS", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Look in the charity shop",
            "description": "You did a shift there once.",
            "conditions": {"happened": [{"event": "thrift_first_shift"}]},
            "critical_success": "There it is on the shelf, with a banknote for a bookmark. The fine is waived and the note is yours.",
            "success": "Third shelf down, fifty pence. The library takes it back and tears up the fine.",
            "mild_success": "It's there, but you have to buy it back with a small fee on top.",
            "mild_failure": "They sold it on Tuesday.",
            "failure": "You find the sequel and are fined for that too.",
            "critical_failure": "The librarians find you in the charity shop holding it, assume the worst and fine you all over again.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_success": "-XS", "critical_failure": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
