# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   household_night_errands [vampire_household/household_night_errands.py]: any option except send_regrets (next day), if its conditions hold
# --- End of story links ---

# By Invitation, part one: a letter that's very hard to say no to. The engine
# books this card itself (engine/memberships.py). Every answer but the
# regrets leads to household_night_errands.

EVENT = {
    "id": "household_the_invitation",
    "title": "By Invitation",
    "description": "A card has come by bat. 'Lady Sallow of Sallow House requests the pleasure of your company,' it says, in ink the colour of good gravy. 'Our Mr Hobday has been the household's human for sixty-one years, and would like to sit down.'\n\nThe bat is waiting for a reply. It has folded its wings and made itself comfortable.",
    "followup_only": True,
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "sets": {"flags": ["had_faction_story"]},
    "options": [
        {
            "label": "Write back and say yes",
            "key": "write_back_yes",
            "description": "In your very best joined-up writing.",
            "critical_success": "Your reply is so handsome that Lady Sallow has it framed. The bat bows before it leaves.",
            "success": "A neat yes, correctly blotted. The bat tucks it under its wing and sets off, pleased with you.",
            "mild_success": "You say yes, with one crossing out. The bat looks at the crossing out, then takes it anyway.",
            "mild_failure": "You spell 'pleasure' two ways. The bat waits while you think about it, and you're still expected tonight.",
            "failure": "You knock the ink over. The bat takes the whole wet page as a yes, and a very strong one.",
            "critical_failure": "You write 'Come in any time' at the bottom, out of habit. You've a house guest until the small hours, and you're expected tomorrow too.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Go round and ask what's involved",
            "key": "call_at_sallow_house",
            "description": "Nobody signs up for anything just because a bat asked.",
            "critical_success": "Mr Hobday gives you the tour, a slice of seed cake and the good chair. 'You ask questions,' he says, delighted. 'They'll like that.'",
            "success": "Mr Hobday explains it all over tea: errands, manners, the odd angry caller. It sounds rather interesting.",
            "mild_success": "Mr Hobday explains most of it and dozes off before the end. You've agreed to something by then.",
            "mild_failure": "You knock and wait to be asked in. Nobody asks. It's their little joke, and it goes on for an hour.",
            "failure": "You walk straight in without being asked. There's a shocked silence, and you're given errands as a punishment.",
            "critical_failure": "You stride in, sit in her ladyship's chair and put your feet up. You'll be running errands to make up for this.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
        {
            "label": "Send your very polite regrets",
            "key": "send_regrets",
            "description": "It can be done. It just takes four drafts.",
            "critical_success": "Your refusal is so polite that nobody at Sallow House can find anything rude in it. A ham arrives with their best wishes, and that's the end of it.",
            "success": "You say no without upsetting anyone at all, which nobody has managed since 1840. Nothing more is said.",
            "mild_success": "Your regrets are accepted. The bat sighs heavily, has a biscuit and goes.",
            "mild_failure": "Your regrets are accepted a little stiffly. A card comes back that says only 'Quite.' That's the end of it.",
            "failure": "Your regrets are read aloud to the whole household, twice. You won't be asked again.",
            "critical_failure": "You end on 'no thanks'. Lady Sallow has to lie down. You won't be asked again by anyone with a cape.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "choice_sets": {"rep": {"vampires": "-1"}},
        },
        {
            "label": "Ask Mr Ashgrove what it means",
            "key": "ask_mr_ashgrove",
            "description": "He'll know. You'll have to invite him in first.",
            "conditions": {"cast": {"vampire": "met"}},
            "critical_success": "'My dear, it's an honour,' says Mr Ashgrove, and writes such a good letter about you that Sallow House sends a carriage.",
            "success": "Mr Ashgrove explains that it isn't a thing one refuses, lends you a tie and walks you to the gate.",
            "mild_success": "Mr Ashgrove says you'll be fine, probably, and tells you about his own evening at length.",
            "mild_failure": "Mr Ashgrove is hurt that they didn't ask him first. You go to Sallow House with no advice at all.",
            "failure": "Mr Ashgrove gives you all the wrong advice, from 1780. You arrive with a gift of snuff.",
            "critical_failure": "Mr Ashgrove tells you to arrive at noon. You're left on the step for seven hours, and then given errands.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
