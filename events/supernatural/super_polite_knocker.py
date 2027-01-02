# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_polite_knocker [supernatural/after_super_polite_knocker.py]: say_come_in on a win (in 2 to 8 days)
#   after_super_polite_knocker_badly [supernatural/after_super_polite_knocker_badly.py]: say_come_in on a loss (in 2 to 8 days)
# --- End of story links ---

# The Polite Knocker

EVENT = {
    "id": "super_polite_knocker",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "The Polite Knocker",
    "description": "Someone knocks on your front door at 9pm. Three soft, apologetic knocks. When you open it, nobody is there, but the doormat has been neatly wiped and a tiny 'sorry to bother you' hangs in the air.\n\nThen, from the back door, three more knocks. Just as polite.",
    "options": [
        {
            "label": "Say 'come in'",
            "description": "Manners cost nothing.",
            "critical_success": "Something comes in, wipes its feet, sits on the sofa for ten minutes and leaves a perfectly folded blanket. You feel looked after.",
            "success": "A faint draught enters and sits down. It leaves again quietly, taking your stress with it.",
            "mild_success": "Nothing visibly happens, but the kettle clicks on by itself. You have a very nice cup of tea.",
            "mild_failure": "The knocking stops, then starts again at the window. Slightly more hopeful.",
            "failure": "Something comes in and apologises loudly for nearly an hour about nothing in particular.",
            "critical_failure": "You are now apologised to every day for a week. It is exhausting.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["was_vampire"], "form": ["human"]},
                    "success": "You know what an invitation means to a certain sort of visitor. It's touched. It leaves quietly, taking your stress.",
                    "failure": "You of all people should know better than to say that. It apologises in your hallway for an hour.",
                }
            ],
        },
        {
            "label": "Knock back",
            "description": "Politely, three times.",
            "critical_success": "A long thoughtful pause, then three gentle knocks in reply. You have a short, perfect exchange, like old friends.",
            "success": "The knocks settle into a friendly rhythm and fade out. The house feels warm.",
            "mild_success": "You knock, it knocks, you knock again. It's a short, awkward game of knocking back and forth.",
            "mild_failure": "You knock too hard and the silence that follows is deeply embarrassed.",
            "failure": "You knock back and are knocked at by every door in the house. It's overwhelming.",
            "critical_failure": "The knocking comes back every ten minutes for the rest of the night. It's sorry, but it won't stop.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "super_banshee_bin_day"}]},
                    "success": "Next door's banshee joins in from her side. The knocks and the wail find a friendly rhythm and fade.",
                    "failure": "Every door knocks, and the banshee wails that some people have to be up for the bins.",
                }
            ],
        },
        {
            "label": "Ignore it",
            "description": "Pretend you're not in.",
            "critical_success": "The knocking stops with a long, understanding sigh, and you sleep very well.",
            "success": "It goes away. You hear faint footsteps leaving, which is oddly considerate.",
            "mild_success": "It stops after a while, but you feel mildly rude in the morning.",
            "mild_failure": "It knocks all night, every hour, very softly. You hear every one.",
            "failure": "You hear a gentle 'excuse me' through the letterbox. It's worse than shouting.",
            "critical_failure": "You find a card on the mat in the morning: 'Sorry we missed you.' It's got your name on it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
        {
            "label": "Leave a note on the door",
            "description": "'Back later. Please try again.'",
            "critical_success": "The note is replaced by a thank-you note, a small bunch of grass and a very quiet round of applause.",
            "success": "The note vanishes and the knocking stops. A small, tidy message appears: 'Understood.'",
            "mild_success": "The note is corrected for grammar and returned. You feel a bit told off.",
            "mild_failure": "The note is answered with a longer note. You can't read it.",
            "failure": "The note is answered with a very long list of complaints about the door.",
            "critical_failure": "The door is changed to a different colour overnight, with a note: 'Better?'",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+XS", "stress": "-XS"},
        },
        {
            "label": "Receive it the Sallow House way",
            "key": "member_receive_it_properly",
            "description": "Name, business and boot scraper, before anyone comes in.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "It gives a name from 1640, presents a silver teaspoon of thanks and goes away perfectly satisfied.",
            "success": "You ask its business through the door. It only wanted to say goodnight. It says it, and goes.",
            "mild_success": "It gets flustered by the questions, mumbles and leaves a button on the step.",
            "mild_failure": "It has no visiting card, and waits all evening while it tries to make one.",
            "failure": "It takes offence at being asked, and knocks on every window to say so.",
            "critical_failure": "Your manners are so good that it brings friends. You're welcoming visitors until morning.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
