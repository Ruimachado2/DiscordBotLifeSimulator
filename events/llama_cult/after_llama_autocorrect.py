# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_autocorrect [llama_cult/autocorrect.py]: apologise_to_the_man_in_the_robe on a win (in 2 to 8 days)
# May book:
#   then_llama_autocorrect [llama_cult/then_llama_autocorrect.py]: write_it_with_him on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_autocorrect, when "apologise_to_the_man_in_the_robe" went well.

EVENT = {
    "id": "after_llama_autocorrect",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_autocorrect",
        "option": "apologise_to_the_man_in_the_robe",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "His Turn to Say Sorry",
    "description": "The man in the beige robe took your apology kindly. He's back, rather nervous, because he has **someone of his own to apologise to**, and you seem to be good at it.",
    "options": [
        {
            "label": "Write it with him",
            "description": "Short and sincere.",
            "critical_success": "It's so lovely that all is forgiven at once and he gives you a hand-knitted case for your phone.",
            "success": "It goes down well and he beams.",
            "mild_success": "Accepted, mostly. There's still the matter of a teapot.",
            "mild_failure": "Your draft is too grand and he has to cross most of it out.",
            "failure": "Your phone changes the words by itself, and it now reads 'I am so llama'.",
            "critical_failure": "The reply is a longer complaint, addressed to you.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {"critical_success": {"cult": "+2"}, "success": {"cult": "+1"}},
        },
        {
            "label": "Go along for support",
            "description": "Stand just behind him.",
            "critical_success": "The visit ends in hugs and flapjacks all round.",
            "success": "Your quiet nodding does the trick.",
            "mild_success": "It goes all right, after a long pause on the doorstep.",
            "mild_failure": "He pushes you forward and you apologise for something you didn't do.",
            "failure": "You're asked to leave, politely, by both of them.",
            "critical_failure": "You end up in the middle of a contest to see who is the most humble. It lasts until dark.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"success": {"cult": "+1"}, "critical_failure": {"cult": "-1"}},
        },
        {
            "label": "Say you're no expert",
            "description": "And shut the door gently.",
            "critical_success": "He calls it the humblest thing he's ever heard, and leaves a cake.",
            "success": "He nods with deep respect and goes.",
            "mild_success": "He goes, a little sad.",
            "mild_failure": "He waits on the step in case you change your mind.",
            "failure": "He thinks you're angry, and apologises to you for an hour.",
            "critical_failure": "Your phone starts saying 'llama' again, just once a day, at the worst moment.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "standing": {"critical_failure": {"cult": "-1"}},
        },
    ],
}
