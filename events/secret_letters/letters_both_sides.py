# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   letters_pemberton_asks [secret_letters/letters_pemberton_asks.py]: any option except tell_him_who_wrote_it (next day)
# May book:
#   letters_bandstand [secret_letters/letters_bandstand.py]: any option on a win (next day), if its conditions hold
#   letters_wrong_doors [secret_letters/letters_wrong_doors.py]: any option on a loss (next day), if its conditions hold
# --- End of story links ---

# Dear Mr Pemberton, part three: writing both halves. A lie told earlier
# has to be kept straight. A success leads to letters_bandstand, a
# failure to letters_wrong_doors.

EVENT = {
    "id": "letters_both_sides",
    "title": "Both Sides of the Correspondence",
    "description": "It hasn't taken long. You're already writing to yourself twice a day.\n\nThis morning you were hurt by something you'd said. You've demanded an apology, and you aren't sure you'll give yourself one. They've fallen out about whether milk goes in first. You're on both sides. You've ink on your ear.\n\n{baker} wants hers by noon, and {neighbour} is at the gate with his watch out.",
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
            "event": "letters_pemberton_asks",
            "option": "help_him_say_it_in_his_own_words",
        },
        {
            "event": "letters_pemberton_asks",
            "option": "give_him_a_past",
        },
        {
            "event": "letters_pemberton_asks",
            "option": "write_it_in_bin_days",
        },
    ],
    "options": [
        {
            "label": "Keep the story straight",
            "description": "Who's been to Madeira? Was there a squid?",
            "conduct": "shifty",
            "conditions": {
                "flags": [
                    "letters_lie",
                ],
            },
            "critical_success": "You bring every last lie together in one paragraph, and say they gave it all up for love. They want to meet. You could have been a novelist.",
            "success": "You've made a chart, with string. Not one slip. They want to meet, and sooner or later somebody's got to break it to them about the sea.",
            "mild_success": "You get all the facts in the right order, more or less. They're longing to meet each other, whoever they are.",
            "mild_failure": "You've crossed out Madeira and put Margate. While you're worrying about that you post them the wrong way round.",
            "failure": "You've sunk the boat in one letter and gone sailing in the next. In the panic you put both letters through the wrong doors.",
            "critical_failure": "There was a squid, and you've married it. You've no idea who's writing to whom. Both letters go through the wrong doors.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Take the lies out, one at a time",
            "description": "A leak in the boat. A smaller sea.",
            "conduct": "honest",
            "conditions": {
                "flags": [
                    "letters_lie",
                ],
            },
            "critical_success": "You take away every lie, and what's left is better. They'd both rather hoped that it would be. They want to meet.",
            "success": "You sink the boat in one line. 'I'm glad,' you're asked to write back. 'I'm not good with boats.' They want to meet.",
            "mild_success": "By Thursday there's no yacht and no captain, just two people who like the same sort of rain. They want to meet.",
            "mild_failure": "You get rid of the sea, but he's already bought the hat. In the fuss you mix up the envelopes.",
            "failure": "You confess to the wrong one. To put it right you write two more, and post them the wrong way round.",
            "critical_failure": "You take out so many that there's hardly anything left but 'Dear'. You post it through the wrong doors, twice.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "-letters_lie",
                ],
            },
        },
        {
            "label": "Write about the weather",
            "description": "It's safe, and there's plenty.",
            "critical_success": "You write about one small cloud and which of their houses it's over. They both keep the letter. They want to meet.",
            "success": "'It's brightening up over by you,' you write, and they both go to their windows and look. They want to meet.",
            "mild_success": "It's cloudy, they agree. It's surprisingly tender. They want to meet.",
            "mild_failure": "You put the right weather in the wrong envelope.",
            "failure": "It's so dull that you nod off, and post them in your sleep, the wrong way round.",
            "critical_failure": "You write about the same storm from both windows and disagree about it. In the row that follows, both letters go through the wrong doors.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Get Mrs Dallow in on it",
            "description": "She's read the envelopes. She's got questions.",
            "conditions": {
                "cast": {
                    "postie": "met",
                },
            },
            "critical_success": "Mrs Dallow tells you which one's answered first, and it's one you haven't written yet. It's very good. You copy it out. They want to meet.",
            "success": "Mrs Dallow hands each one over with a look. It speeds things up no end. They want to meet.",
            "mild_success": "Mrs Dallow says she's seen worse, and gets them there on time. They want to meet.",
            "mild_failure": "Mrs Dallow drops the bag, sorts it by smell and gets them the wrong way round.",
            "failure": "Mrs Dallow is very quick about it. So quick that both of them get both.",
            "critical_failure": "Mrs Dallow delivers next week's letters first. They've both read how it turned out, and each came through the wrong door.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Do them both at once, one in each hand",
            "description": "You can write with both hands. You've decided.",
            "critical_success": "You sit back and let them get on with it. You learn something about the milk. They want to meet.",
            "success": "The two hands start finishing each other's sentences. They want to meet.",
            "mild_success": "Your left hand's a bit grumpy, which suits him. They want to meet.",
            "mild_failure": "They're both fine. You just can't tell which hand was which. You guess, and it's wrong.",
            "failure": "One's in mirror writing, and the other's signed with a drawing of a horse. You put them through the wrong doors.",
            "critical_failure": "Your left hand has its own ideas. It asks the bin men to marry it. Both letters go through the wrong doors.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}
