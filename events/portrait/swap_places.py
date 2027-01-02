# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   portrait_old_habits [portrait/old_habits.py]: any option except let_him_just_look on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# A way out: somebody would rather be a painting.

EVENT = {
    "id": "portrait_swap_places",
    "title": "I'd Give Anything",
    "forms": ["portrait"],
    "weight": 1,
    "weight_grows": 4,
    "description": "There's a man who comes in every lunchtime to eat his sandwich on the bench in front of you. Today he doesn't open the sandwich.\n\n'Look at you,' he says. 'No emails. No meetings. Nobody wanting anything. I'd give *anything* to swap.' All along the gallery, the paintings wait to see what you'll do.",
    "options": [
        {
            "label": "Take him up on it",
            "description": "He did say anything.",
            "critical_success": "He settles into the frame as if it had been made for him. The lady with the lute moves over. You're human, and he waves you off.",
            "success": "He takes one step forward, and you take one step out. You're human, on a bench, with a sandwich. He's never looked so peaceful.",
            "mild_success": "You change places, with a bit of a squeeze at the shoulders. You're human. He looks a bit startled, but he's smiling.",
            "mild_failure": "'If only,' he says, and gets up. He leaves the crusts.",
            "failure": "He gets one arm in, remembers he's left the oven on, and takes his arm back.",
            "critical_failure": "You reach out, he reaches in, and his phone rings. 'I've got to take this,' he says.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Warn him about it, honestly",
            "description": "The view never changes. The lemon never stops.",
            "critical_success": "He says that it's the best advice he's ever had. He pulls you out, human, and buys you lunch. The frame stands empty, and people say it's the best thing in the museum.",
            "success": "He laughs for the first time in months, pulls you out by the wrist, and goes and quits his job. You're both free.",
            "mild_success": "He thinks about it, then holds out a hand to help you down. You're human. He says he'll just have a week off.",
            "mild_failure": "'It still sounds better,' he says, but his lunch hour's over.",
            "failure": "He nods along and tells you about his manager. He goes back to work, and nobody has swapped anything.",
            "critical_failure": "He hears a painting talk and leaves through a window. It was a ground-floor window, happily.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "sets": {"form": "human"},
        },
        {
            "label": "Let him just look",
            "description": "It seems to be helping.",
            "critical_success": "Years later he'll tell people that a painting saved his life. You just thought he had a kind face.",
            "success": "He gets up with his shoulders down where they belong. 'Same time tomorrow,' he says.",
            "mild_success": "He eats his sandwich in the end. It's a nice, quiet lunch.",
            "mild_failure": "He looks at you and sighs. You look at him and sigh.",
            "failure": "He cries into his sandwich. You can't pass him a tissue.",
            "critical_failure": "He looks for so long that the attendant thinks he's an exhibit and dusts him.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
            "conduct": "kind",
        },
    ],
}
