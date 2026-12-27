# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_glove_note_writer [alien_abduction/glove_note.py]: take_it_home on high failure (in 2 to 6 days)
# --- End of story links ---

# One Glove

EVENT = {
    "id": "alien_lost_property_glove",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.5,
    "title": "One Glove",
    "description": "There is a single glove on the bus stop bench. It has seven fingers and is faintly warm. A note pinned to it says: 'PLEASE RETURN. VERY IMPORTANT. LEFT HAND.'\n\nThere is no return address. Just a small drawing of a sad moon.",
    "options": [
        {
            "label": "Hand it in at lost property",
            "conduct": "honest",
            "description": "The sensible, grown-up thing.",
            "critical_success": "The clerk files it under 'Gloves, Unusual' and, a week later, a cheque arrives from a very grateful moon.",
            "success": "The clerk stamps a form and a reward envelope turns up in the post. Inside: a coupon for an intergalactic carwash.",
            "mild_success": "The clerk accepts the glove and wishes you a nice day. You feel pleasantly virtuous.",
            "mild_failure": "The clerk says they have forty of these already. You are asked to join a queue.",
            "failure": "The form needs your name, address and the glove's feelings. You give up after three pages.",
            "critical_failure": "The clerk puts the glove on, vanishes for an hour, then reappears with different hair. You don't get your pen back.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Wait for the owner",
            "description": "Someone will come looking.",
            "critical_success": "A very polite visitor arrives at dusk, thanks you with a tiny bow and leaves behind a shimmering gift: the Sad Moon's Second Thought.",
            # A new gift always arrives with all its rerolls.
            "critical_success_sets": {
                "flags": [
                    "item_sad_moons_second_thought",
                    "-second_thought_used_1",
                    "-second_thought_used_2",
                ]
            },
            "success": "A tall figure collects the glove at sunset and shakes your hand with its other, normal, hand.",
            "mild_success": "Nobody comes, but you meet three people who also wanted to wait. You start a small bus-stop club.",
            "mild_failure": "It rains for two hours. Nobody comes. The glove gets slightly warmer and smells of cinnamon.",
            "failure": "You miss your bus, the next one and the one after that. The glove is still there. It seems to be waiting too.",
            "critical_failure": "The glove flexes. You've been holding hands with it for twenty minutes and nobody has said anything.",
            "checks": {"stress": -1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Try it on",
            "description": "It's probably just a glove.",
            "critical_success": "The glove fits perfectly and you can suddenly play any instrument. Briefly. Enough for a fantastic busk.",
            "success": "Your hand glows a friendly blue and you feel vaguely wise for the rest of the afternoon.",
            "mild_success": "It tickles a bit. You can feel faint vibrations from a distant star, which is mildly pleasant.",
            "mild_failure": "The glove only half fits. Your fingers go numb in an interesting way.",
            "failure": "It will not come off. You spend an evening trying everything, including butter.",
            "critical_failure": "It will not come off and keeps waving at strangers on its own. A tourist takes a picture. It goes viral.",
            "checks": {"intelligence": -1},
            "effects": {"happiness": "+S", "social": "-XS"},
        },
        {
            "label": "Take it home",
            "description": "Finders keepers, surely.",
            "critical_success": "The glove turns out to be a very good oven mitt. You make the best roast of your life.",
            "success": "The glove sits happily on the mantelpiece and hums at night. It's oddly comforting.",
            "mild_success": "You use it as a dustpan for two days, then feel bad and give it back to the bench.",
            "mild_failure": "It keeps drifting back to the bus stop. You walk it home three times.",
            "failure": "You find a second note in your hallway: 'THEY SAW YOU.' It is unsigned and quite petty.",
            "critical_failure": "A sulky cloud follows you around for a week, raining only on you. It is surprisingly specific.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
    ],
}
