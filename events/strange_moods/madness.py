# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   strange_mood_armchair_letter [strange_moods/lamp_and_armchair.py]: embrace_the_madness on a win (in 15 to 45 days)
# --- End of story links ---

# A way back from the madness a failed strange mood leaves.

EVENT = {
    "id": "strange_mood_madness",
    "title": "Talking to the Furniture",
    "description": "Since the strange mood ended badly, the character hasn't been right. They've been having long, serious conversations with the armchair. The armchair, they say, has been very understanding.\n\nSomething has to be done. Or does it?",
    "conditions": {"flags": ["gone_mad"]},
    "weight": 2,
    "options": [
        {
            "label": "Get proper help",
            "description": "A doctor. A real one.",
            "critical_success": "The doctor is wonderful. With time, rest and some very good advice, the madness lifts completely. They even apologise to the armchair before they stop talking to it.",
            "success": "Treatment works. Slowly, the world comes back into focus.",
            "mild_success": "It's slow, but it's working. They still say goodnight to the armchair, but only out of politeness.",
            "mild_failure": "The first doctor isn't right for them. They try again next month.",
            "failure": "They spend the appointment introducing the doctor to the armchair. It doesn't go well.",
            "critical_failure": "They convince the doctor that the armchair needs therapy too. Now there are two of them.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "money": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-gone_mad"]},
        },
        {
            "label": "Rest, routine and long walks",
            "description": "Slowly, gently, back to normal.",
            "critical_success": "Weeks of calm routine do wonders. One morning they wake up, look at the armchair and realise it's just an armchair. They're back.",
            "success": "The quiet life helps. The madness fades like a bad dream.",
            "mild_success": "Slowly, things get better. The armchair is mentioned less and less.",
            "mild_failure": "The routine helps, but the armchair still has opinions.",
            "failure": "On a long walk they meet a bench that 'gets them'. Now there are two of them.",
            "critical_failure": "They walk for so long they get lost, and the madness takes the scenic route back.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-gone_mad"]},
        },
        {
            "label": "Embrace the madness",
            "description": "Maybe the armchair is right.",
            "critical_success": "They lean into it so completely that it becomes art. A gallery shows 'Conversations with an Armchair'. It sells out, and the madness quietly leaves, satisfied.",
            "success": "They decide the madness is a feature. It's oddly freeing, and it fades on its own.",
            "mild_success": "They're happier mad, honestly. The armchair agrees.",
            "mild_failure": "The madness gets more ambitious. The sofa is now involved.",
            "failure": "The furniture holds a meeting. They're not invited.",
            "critical_failure": "They move into the armchair. Not onto. Into. Nobody knows how.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "difficulty": "hard",
            "sets": {"flags": ["-gone_mad"]},
        },
        {
            "label": "Ask {friend} to sit with you",
            "description": "Them, you and the armchair.",
            "conditions": {"flags": ["best_friend"]},
            "critical_success": "{friend} listens to the armchair's whole side of things, politely, and by evening you're both only talking to each other.",
            "success": "{friend} sits on the arm and chats about ordinary things until the ordinary things win.",
            "mild_success": "{friend} stays the week. It gets quieter.",
            "mild_failure": "{friend} agrees with the armchair to be kind, which doesn't help.",
            "failure": "{friend} sits on the armchair. There are words.",
            "critical_failure": "{friend} starts hearing it too, and you both go to bed early to think about it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-gone_mad"]},
        },
    ],
}
