# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   household_the_invitation [vampire_household/household_the_invitation.py]: any option except send_regrets (next day)
# May book:
#   household_etiquette [vampire_household/household_etiquette.py]: any option except hand_the_list_back (next day), if its conditions hold
# --- End of story links ---

# By Invitation, part two: a trial run of errands after dark. Doing them well
# sets household_reliable. Handing the list back ends the story.

EVENT = {
    "id": "household_night_errands",
    "title": "Errands After Dark",
    "description": "Mr Hobday hands you the list and a torch. Collect the capes from the all-night cleaner. Return her ladyship's library book, due in 1911. Fetch two bags of soil from the old country, which is now a garden centre car park.\n\n'All before dawn,' he says. 'And don't ask anybody to invite you anywhere.'",
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "after": [
        {"event": "household_the_invitation", "option": "write_back_yes"},
        {"event": "household_the_invitation", "option": "call_at_sallow_house"},
        {"event": "household_the_invitation", "option": "ask_mr_ashgrove"},
    ],
    "options": [
        {
            "label": "Do the whole list, properly",
            "key": "do_the_whole_list",
            "description": "Every item, in order, with receipts.",
            "critical_success": "You're back by midnight with everything, the receipts in date order and a coupon. Mr Hobday has to sit down.",
            "success": "Capes, book, soil: all done before the birds start. Mr Hobday ticks every line and nods.",
            "mild_success": "All done, though one cape comes back a size smaller. Mr Hobday says nobody will mention it.",
            "mild_failure": "You get two out of three and a fine for the library book, which you pay yourself.",
            "failure": "Dawn finds you in the car park with one bag of soil and somebody else's anorak.",
            "critical_failure": "The bag splits, the capes fall in it and the library sends a very quiet woman after you. You pay up.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
            "sets": {"flags": ["household_reliable"]},
        },
        {
            "label": "Plan a clever route",
            "key": "plan_a_clever_route",
            "description": "There's a way to do it all in one loop.",
            "critical_success": "Your route is so good that Mr Hobday copies it into the household book, under your name.",
            "success": "One neat loop, never going back the same way, and home with an hour to spare. Very nicely done.",
            "mild_success": "The loop works, apart from a gate that turns out to be locked. You arrive just ahead of the sun.",
            "mild_failure": "Your map is upside down. You finish most of it, and tell Mr Hobday the book was 'already returned'.",
            "failure": "Your clever route crosses a canal. Vampire soil, it turns out, does not float.",
            "critical_failure": "You end up in the next county at sunrise with sixty capes that belong to a choir. Getting home costs a fortune.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"flags": ["household_reliable"]},
        },
        {
            "label": "Cut a few corners",
            "description": "Soil is soil. There's some in your own garden.",
            "conduct": "shifty",
            "critical_success": "Nobody can tell. Lady Sallow says she's never slept in soil so rich, and asks where you got it. You smile.",
            "success": "The garden soil passes. There's a worm in it, which her ladyship thinks shows it's very good soil.",
            "mild_success": "You get away with it, apart from a tulip bulb that turns up in the coffin in spring.",
            "mild_failure": "Mr Hobday sniffs the soil, looks at you for a long moment and says nothing at all.",
            "failure": "The soil has cat in it. There's no hiding that. You're sent out again.",
            "critical_failure": "Your soil has an ants' nest. Sallow House is evacuated into the night in its pyjamas.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Hand the list back and go home",
            "key": "hand_the_list_back",
            "description": "You like your nights for sleeping.",
            "critical_success": "Mr Hobday quite understands. He slips you a tin of seed cake and wishes he'd done the same in 1961.",
            "success": "'No hard feelings,' says Mr Hobday, and you're in bed by ten. That's the end of it.",
            "mild_success": "He takes the list back with a small sigh. You sleep well, mostly.",
            "mild_failure": "He takes the list and keeps your torch. Sallow House won't be in touch.",
            "failure": "A bat hangs outside your window all night, looking disappointed. Then it goes, for good.",
            "critical_failure": "You hand back the wrong list. Sallow House now has your shopping, and a low opinion of you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {"rep": {"vampires": "-1"}},
        },
    ],
}
