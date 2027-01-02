# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_dubious_mermaid [museum/dubious_mermaid.py]: tell_the_truth on a big win (in 3 to 8 days)
# --- End of story links ---

# Save Our Mermaid

EVENT = {
    "id": "mus_mermaid_petition",
    "title": "Save Our Mermaid",
    "description": "Since you said what you said about the smoked fish, people have started a petition, a list of names asking for something. Three hundred people want the mermaid back as she was, with no questions asked. They would like a word at the museum.",
    "after": {
        "event": "mus_dubious_mermaid",
        "option": "tell_the_truth",
        "outcome": "big_win",
        "in_days": [3, 8],
    },
    "once": True,
    "options": [
        {
            "label": "Stand by what you said",
            "key": "stand_by_the_kipper",
            "description": "Facts are facts.",
            "critical_success": "Your speech is so fair to both halves that the petitioners sign a second petition, thanking you.",
            "success": "You hold your ground, kindly. Most of them go home to think about kippers.",
            "mild_success": "Some of them see it. The rest agree to differ, loudly.",
            "mild_failure": "They listen, then chant 'MER-MAID' over the end.",
            "failure": "Someone waves the petition under your nose until you sneeze on it.",
            "critical_failure": "They vote you the least magical person in the county, and print badges.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
        },
        {
            "label": "Sign the petition yourself",
            "description": "Some things shouldn't be asked.",
            "critical_success": "You sign with such a flourish that the whole foyer cheers. The curator looks ten years younger.",
            "success": "You add your name. The mermaid stays genuine, and everyone's your friend.",
            "mild_success": "You sign, and are reminded what you said last time.",
            "mild_failure": "Your pen runs out halfway through your surname.",
            "failure": "Both sides now think you're on the other one.",
            "critical_failure": "You're quoted on a banner saying the exact opposite of what you meant.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Send a note instead",
            "key": "send_a_note_instead",
            "description": "Very brave, on paper.",
            "critical_success": "Your note is read out, and it's so tactful that the whole row is settled by teatime.",
            "success": "The note does the job while you have a bath.",
            "mild_success": "The note is received. So is your address.",
            "mild_failure": "The note is read out in a silly voice.",
            "failure": "The note goes astray and the petition arrives at your door.",
            "critical_failure": "The note ends up in the case, labelled as an exhibit: COWARD, MODERN.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
