# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_hamster_coup [school/hamster_coup.py]: negotiate_with_nibbles on a win (in 30 to 80 days)
# --- End of story links ---

# Nibbles writes up the siege of Room 4B (school_hamster_coup).

EVENT = {
    "id": "school_nibbles_memoir",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "school_hamster_coup",
        "option": "negotiate_with_nibbles",
        "outcome": "win",
        "in_days": [30, 80],
    },
    "title": "My Struggle for Seeds",
    "description": "A very small parcel arrives. It is a book: the life story of Nibbles, who used to live in Room 4B, written on sticky notes tied with a hair bobble.\n\nChapter seven is about you. A note asks if you would write the introduction.",
    "options": [
        {
            "label": "Write a kind introduction",
            "key": "write_a_warm_foreword",
            "description": "Remember the good bits of the siege.",
            "critical_success": "Your introduction is so moving that the book sells more than the school's own booklet. A sunflower seed arrives for every copy.",
            "success": "You write of a tough but fair hamster. A thank-you note arrives, lightly nibbled.",
            "mild_success": "He cuts it to one line: 'I was there.'",
            "mild_failure": "You spell 'barricade' wrong and he sends it back, with a sticky note.",
            "failure": "He says you've made it all about yourself.",
            "critical_failure": "He prints your introduction with every other word chewed out. It now reads like you are admitting to a crime.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Correct chapter seven",
            "description": "That is not how the talks went.",
            "critical_success": "He reads your notes, sighs and admits you made a fair deal. The second edition says so.",
            "success": "He changes 'the human begged' to 'the human asked'. A fair result.",
            "mild_success": "He adds your version as a footnote, in very small writing.",
            "mild_failure": "He stands by every word and calls you 'the government'.",
            "failure": "A second volume is announced. It is entirely about you.",
            "critical_failure": "He barricades your bookshelf until the matter is settled. It takes a week and a lot of seeds.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it on the shelf",
            "description": "You've moved on from Room 4B.",
            "critical_success": "Years from now it turns out to be a first edition, and you're very pleased you kept it.",
            "success": "It looks rather distinguished next to the cookery books.",
            "mild_success": "It smells faintly of sawdust, for ever.",
            "mild_failure": "You feel as if the book is watching you.",
            "failure": "A sticky note appears on the fridge: 'COWARD'.",
            "critical_failure": "Overnight the whole shelf is rearranged so that his book is the only one you can reach.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
