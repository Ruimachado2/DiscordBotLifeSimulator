# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_shared_playlist [friends/after_friend_shared_playlist.py]: turn_up_as_the_nan on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_shared_playlist, when "turn_up_as_the_nan" went badly.

EVENT = {
    "id": "then_friend_shared_playlist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_shared_playlist",
        "option": "turn_up_as_the_nan",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Nan Returns",
    "description": "Your **turn as a nan at shanty night** did not go down well. The organiser has sent a kindly message: 'We've been talking. Come back on Friday, as yourself. Bring your actual voice.'",
    "options": [
        {
            "label": "Go as yourself and sing",
            "description": "No shawl, no hiding.",
            "critical_success": "One honest verse and the room is yours. All is forgiven and the first round is on them.",
            "success": "You sing it straight and they roar the chorus back.",
            "mild_success": "You're a bit flat, but everyone joins in to cover you.",
            "mild_failure": "Your own voice turns out to be the sillier one.",
            "failure": "You're still remembered as the nan, and called it all night.",
            "critical_failure": "Your voice goes on the high note and a glass is said to have cracked.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Write them a new shanty",
            "description": "Make amends in verse.",
            "critical_success": "It's a masterpiece about the whole group, and they sing it every week from now on.",
            "success": "A good tune and a warm welcome back.",
            "mild_success": "One verse is excellent. The other five are there.",
            "mild_failure": "Nothing rhymes with 'playlist'.",
            "failure": "It accidentally insults the organiser.",
            "critical_failure": "It's to the tune of the song you tried to delete, and they think you're mocking them.",
            "effects": {"intelligence": "+M", "social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Stay home with the kettle",
            "description": "The shanties can manage without you.",
            "critical_success": "You have the quietest, loveliest Friday, and they send a crisp packet signed by all to say no hard feelings.",
            "success": "A peaceful night. Not one 'heave ho'.",
            "mild_success": "Peaceful, apart from a voice note of them singing.",
            "mild_failure": "They ring you for the chorus, loudly.",
            "failure": "They decide you're sulking.",
            "critical_failure": "They march to your window and sing until the lights go on all down the road.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
