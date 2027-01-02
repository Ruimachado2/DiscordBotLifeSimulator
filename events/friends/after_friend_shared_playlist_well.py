# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_shared_playlist [friends/shared_playlist.py]: delete_the_sea_shanty on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_shared_playlist, when "delete_the_sea_shanty" went well.

EVENT = {
    "id": "after_friend_shared_playlist_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_shared_playlist",
        "option": "delete_the_sea_shanty",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Now About the Nan",
    "description": "You were brave enough to delete the sea shanty from the shared playlist, so your friends have decided you're the one to deal with the other problem: **somebody's nan, singing hymns, at the very end**.",
    "options": [
        {
            "label": "Cut the nan",
            "description": "Be hard-hearted once more.",
            "critical_success": "The nan turns out to be nobody's. The group hails your courage and puts you in charge of snacks and music for ever.",
            "success": "A clean cut and a happier playlist.",
            "mild_success": "It's gone, though one friend looks a bit sad.",
            "mild_failure": "A friend says that was actually their nan.",
            "failure": "The nan reappears at the start.",
            "critical_failure": "Every song is replaced with the nan.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Give her a remix",
            "description": "Add a beat and see.",
            "critical_success": "The nan remix is the song of the summer and your friends can't stop dancing.",
            "success": "It's surprisingly good.",
            "mild_success": "It's odd, but it gets a laugh.",
            "mild_failure": "The beat is off and she sounds cross.",
            "failure": "The app deletes everything except your remix.",
            "critical_failure": "It's played at a full party by mistake and whose work it is comes out at once.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Find out who added her",
            "description": "Play detective.",
            "critical_success": "You trace it to the quietest friend, who bursts into happy tears, and you all sing along.",
            "success": "The mystery is solved and everyone's charmed.",
            "mild_success": "You narrow it to two.",
            "mild_failure": "Each suspect blames you.",
            "failure": "You accuse someone very firmly and wrongly.",
            "critical_failure": "Your questions split the group into two playlists.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
    ],
}
