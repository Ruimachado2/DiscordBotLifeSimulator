# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_noted [neighbours/noted.py]: reply_with_your_own_notes on a loss (in 4 to 8 days)
#   neighbour_six_down [neighbours/six_down.py]: confront_them_in_person on a win (in 5 to 9 days)
# --- End of story links ---

# The Notes

EVENT = {
    "id": "neighbour_passive_aggressive_notes",
    "title": "The Notes",
    "description": "A note appears on your front door. 'Your bin was 4 inches over the line. Just FYI. :)'\n\nBy Wednesday there are notes on the gate, notes on the bin and a note in the fridge, which is troubling, because you are fairly sure the door was locked. The latest is a haiku. It is not a nice haiku.",
    "options": [
        {
            "label": "Reply with your own notes",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "goose_lodger",
                        ],
                    },
                    "mild_success": "Your lodger adds a muddy footprint to your reply. The meaning is unclear but strong.",
                    "success": "Your lodger delivers the note by hand. The notes stop for good, and nobody blames them.",
                    "failure": "Your lodger 'helps' with the reply. It is mostly honking, spelled out.",
                },
                {
                    "conditions": {
                        "flags": [
                            "war_standoff",
                        ],
                    },
                    "mild_success": "After living through a standoff between a street and a saucer, this is amateur stuff.",
                    "success": "You learned your note-writing in the standoff. 'Well played,' they send back, with a single biscuit.",
                },
            ],
            "description": "Fight smiley with smiley.",
            "critical_failure": "Your note is read out by the neighbour at a street meeting, in the voice of a villain. Applause follows. For them.",
            "failure": "You mean to write 'Sorry, I'll move it' but a rogue emoji makes it look like a threat. Cold war begins.",
            "mild_failure": "Your note gets a reply: 'Noted. :)' with no further information. Uncomfortably vague.",
            "mild_success": "Your note starts a tense but polite correspondence, mostly about bin etiquette and parking.",
            "success": "Your reply is so perfectly passive-aggressive that the neighbour sends a grudging 'Well played.' with a single star sticker.",
            "critical_success": "Your notes become a poetry exchange, and then a small anthology. A local café asks to display it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "+XS"},
        },
        {
            "label": "Confront them in person",
            "description": "Look them in the eye. Over a fence.",
            "critical_failure": "You step out to confront them, fall into a thorny hedge and stick there in front of the whole street. The conversation is held in the hedge, for hours.",
            "failure": "The neighbour hides behind a pot plant and answers every question with 'I just care about the street.' You learn nothing.",
            "mild_failure": "The neighbour apologises in a way that makes you feel guilty for being annoyed. A masterclass.",
            "mild_success": "The neighbour admits they get anxious about bins. You agree on a truce and a slightly smaller bin.",
            "success": "A nice chat clears the air. You find out the neighbour is lonely and loves a crossword. The notes stop.",
            "critical_success": "The neighbour weeps with relief, hugs you and bakes you a lemon drizzle cake every week from now on.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
            "critical_failure_effects": {"health": -20, "social": -25},
        },
        {
            "label": "Ignore the notes completely",
            "description": "Serenity now.",
            "critical_failure": "You ignore the notes so hard you miss one that said 'Something of yours is on fire.' Nothing was on fire. But it could have been.",
            "failure": "The ignored notes pile up in the porch like autumn leaves. It starts to feel like an art installation, and a judgement.",
            "mild_failure": "You hold firm, but you find yourself reading each new note on the quiet. Resolve slipping.",
            "mild_success": "You ignore the notes and the notes get quieter. Peace slowly settles on the street.",
            "success": "The notes stop and a plate of biscuits appears on your doorstep with a single smiley face. Victory.",
            "critical_success": "The notes stop, and a card arrives to say you're the 'most tranquil neighbour on the street'. You frame it.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Collect them all",
            "description": "Start a scrapbook. This is a hobby now.",
            "critical_failure": "You paste the notes into a scrapbook and the neighbour sees it through the window. A new note arrives: 'CREEPY. :)'",
            "failure": "You lose the scrapbook in the rain. The notes dissolve into a papery porridge, and one slips into the soup.",
            "mild_failure": "The scrapbook is half finished when the notes dry up. You feel oddly bereft.",
            "mild_success": "You build a handsome collection of notes and cross-reference them. A pattern emerges: the neighbour loves semicolons.",
            "success": "The scrapbook gets so good that you start a small online page about it. It has fourteen followers, all fascinated.",
            "critical_success": "A publisher spots your scrapbook online and offers you a deal for a small gift-book: 'Passive-Aggressive Notes of a Quiet Street'.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Leave a cake under the note",
            "description": "They know you mean it.",
            "conditions": {"flags": ["known_kind"]},
            "critical_success": "The cake goes, and the notes turn into recipes. You're invited to everything.",
            "success": "A small note says 'Lovely. Sorry about the bin.' It's peace.",
            "mild_success": "The notes carry on, but politer.",
            "mild_failure": "The cake is returned with a note about crumbs.",
            "failure": "A fox gets the cake, and you get a note about the fox.",
            "critical_failure": "It was lemon. They're very allergic to lemon, and the whole street hears.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Let the street sort it out",
            "description": "You're their favourite.",
            "conditions": {"flags": ["fulfilled_town"]},
            "critical_success": "The street turns up in slippers. The note writer apologises and washes your windows.",
            "success": "Three neighbours have a word. The notes stop.",
            "mild_success": "The notes move to a different door.",
            "mild_failure": "The street holds a meeting about it that you have to chair.",
            "failure": "It splits the street over bins.",
            "critical_failure": "Both sides claim you, and neither will speak to you.",
            "effects": {"stress": "-L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Mention you know Mayor {mayor}",
            "description": "A word at the top.",
            "conditions": {"flags": ["new_mayor"]},
            "critical_success": "Mayor {mayor} writes the note writer a note. It's on council paper and it ends the matter for ever.",
            "success": "The notes stop at once.",
            "mild_success": "The notes get much smaller.",
            "mild_failure": "{mayor} is busy.",
            "failure": "{mayor} takes their side.",
            "critical_failure": "{mayor} sends a fine for your bin, to be fair.",
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"success": {"council": "+1"}, "critical_failure": {"council": "-1"}},
        },
    ],
}
