# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ghost_put_back [ghost/put_back.py]: any option except write_none_and_stay_dead_a_while on a win (in 4 to 12 days)
# --- End of story links ---

# Human again, but some of it has stuck.

EVENT = {
    "id": "ghost_old_habits",
    "title": "Mind the Door",
    "conditions": {"form": "human"},
    "after": [
        {
            "event": "ghost_put_back",
            "option": "return_the_library_book",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "ghost_put_back",
            "option": "finish_that_argument",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "ghost_put_back",
            "option": "water_the_houseplant",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "once": True,
    "description": "You've been alive again for a while now, and mostly you remember how. But this morning, with a cup of tea in each hand, you walked confidently into a closed door.",
    "options": [
        {
            "label": "Practise with doors",
            "description": "Handle. Turn. Push. Or pull.",
            "critical_success": "You open a door so beautifully that somebody behind you says 'ooh'.",
            "success": "Handle, turn, through. You're practically a professional.",
            "mild_success": "By lunchtime you're managing most of them.",
            "mild_failure": "You can do doors. Now you've forgotten stairs.",
            "failure": "You get it right nine times and celebrate by walking into the frame.",
            "critical_failure": "It was a pull. You find this out with your nose.",
            "checks": {"intelligence": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Stand in a cold spot for old times' sake",
            "description": "The one on the landing.",
            "critical_success": "Something in the cold spot pats you on the back. You say thank you. It's good to be missed.",
            "success": "For a moment you feel light again. Then you go down and have a hot dinner, which is better.",
            "mild_success": "It's peaceful, in a chilly sort of way.",
            "mild_failure": "Somebody asks what you're doing, and you haven't got an answer.",
            "failure": "It's just cold.",
            "critical_failure": "You catch a real cold. You'd forgotten those.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Write to Timothy",
            "description": "He'll be worrying.",
            "critical_success": "The tall figure writes back in person: 'THE BOY SHOWS PROMISE. TAKE YOUR TIME.' You feel wonderful for days.",
            "success": "He got a pass on his work experience. He's framed your letter.",
            "mild_success": "He sends a drawing of a scythe. It isn't very good, but it's kind.",
            "mild_failure": "You get a printed letter, the same one everybody gets, thanking you for dying with them.",
            "failure": "It comes back marked 'NOT KNOWN AT THIS PLANE'.",
            "critical_failure": "Your letter gets him moved to the filing department.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"happened": [{"event": "ghost_work_experience"}]},
            "conduct": "kind",
        },
    ],
}
