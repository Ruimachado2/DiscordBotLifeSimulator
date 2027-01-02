# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_wrong_exam_room [school/wrong_exam_room.py]: do_the_spanish_paper_anyway on a win (in 2 to 8 days)
# --- End of story links ---

# Follows school_wrong_exam_room, when "do_the_spanish_paper_anyway" went well.

EVENT = {
    "id": "after_school_wrong_exam_room_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_wrong_exam_room",
        "option": "do_the_spanish_paper_anyway",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Our Linguist",
    "description": "Ever since you sat a Spanish paper instead of a Geography one, and got some of it right, the school has had you down as **its linguist**. A visitor from Spain arrives this morning and someone has to show them round.\n\nThat someone is you.",
    "options": [
        {
            "label": "Speak confidently",
            "description": "Say every Spanish word you know.",
            "critical_success": "The visitor is delighted, and you chatter in a mix of both languages all day. You've made a real friend.",
            "success": "You get by beautifully on food words and pointing.",
            "mild_success": "The visitor understands about a third and is very kind about the rest.",
            "mild_failure": "You introduce the head teacher as a ham. The visitor agrees, politely.",
            "failure": "You run out of words by the second corridor and walk in silence for an hour.",
            "critical_failure": "You say something so strange that the visitor asks to phone home.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
        },
        {
            "label": "Cram at break",
            "description": "Get the phrasebook out first.",
            "critical_success": "It all sticks. By home time you're dreaming in Spanish, and the language teacher is wiping away happy tears.",
            "success": "You learn enough to manage the tour, and even more.",
            "mild_success": "You manage the tour with the book open the whole way.",
            "mild_failure": "You learn only the chapter about lost luggage and steer everything towards it.",
            "failure": "The words fall out of your head at the school gate.",
            "critical_failure": "You've been revising Portuguese. Nobody finds out until lunch.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Confess it was a mix-up",
            "description": "You do Geography.",
            "critical_success": "The visitor loves maps. You spend a glorious afternoon over the atlas, and nobody needs a verb.",
            "success": "The teacher takes it well, and you show the visitor the good vending machine anyway.",
            "mild_success": "You're let off the tour but put on tea duty.",
            "mild_failure": "The teacher says it's too late to find anyone else. Off you go.",
            "failure": "Nobody believes you. They think you're being modest, and add you to the debating trip.",
            "critical_failure": "Your whole exam gets looked into, with forms, by several serious adults.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
    ],
}
