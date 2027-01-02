# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_shared_playlist [friends/after_friend_shared_playlist.py]: delete_the_sea_shanty on a loss (in 2 to 8 days)
#   after_friend_shared_playlist_well [friends/after_friend_shared_playlist_well.py]: delete_the_sea_shanty on a win (in 2 to 8 days)
# --- End of story links ---

# The Shared Playlist

EVENT = {
    "id": "friend_shared_playlist",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Shared Playlist",
    "description": (
        "Your friends have made a playlist for the weekend and let everyone change it. It is four hours long, begins with a sea shanty (an old sailors' song) and ends with someone's nan singing hymns.\n\nNobody will admit to adding the nan."
    ),
    "options": [
        {
            "label": "Add your own big hit",
            "key": "add_your_own_banger",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "friend_karaoke_slot", "option": "give_it_everything"}
                        ]
                    },
                    "success": "You add the big love song, the one that goes very high at the end. Everyone who was in the pub that night screams with joy.",
                    "failure": "You add the karaoke ballad. Somebody replies with the video of you singing it.",
                }
            ],
            "description": "Fight fire with fire.",
            "critical_success": "Your song starts a spontaneous dance in the kitchen. Someone asks for it at their wedding.",
            "success": "Your song fits perfectly between the shanty and the hymns. Everyone cheers and asks who added it.",
            "mild_success": "One or two people nod and move their shoulders to it. It is quietly deleted by midnight, but you saw the shoulders.",
            "mild_failure": "Your song plays to silence. Somebody says 'is this the one with the whistling?' and moves on.",
            "failure": "Your song gets skipped after eleven seconds by three different people. It becomes a running joke.",
            "critical_failure": "You accidentally add it to all your friends' own music collections. Their morning jogs are now ruined by your choice.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
        {
            "label": "Delete the sea shanty",
            "description": "Somebody has to tidy it up.",
            "critical_success": "The shanty disappears and the playlist suddenly works. You are named head of the playlist, an honour with no duties.",
            "success": "The playlist improves instantly. Nobody notices, which means you did it well.",
            "mild_success": "You delete the shanty. It is back within the hour, but now with an extra verse.",
            "mild_failure": "You delete the wrong track and lose the one song everyone actually liked.",
            "failure": "You are caught mid-delete by the shanty's owner. They stare at you for a very long time.",
            "critical_failure": "The shanty owner starts a rival playlist called 'Songs Without Mercy'. It is three times longer and you are the bad guy in it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_rule_forty_one",
                                "option": "lead_a_midnight_giggle",
                                "outcome": "win",
                            },
                        ],
                    },
                    "failure": "You're caught mid-delete. After leading a whole campsite in a giggle past bedtime, this barely stings.",
                },
            ],
        },
        {
            "label": "Find out who added the nan",
            "text_variants": [
                {
                    "conditions": {"flags": ["demon_haunting"]},
                    "success": "The guilty one is Pib, who says that's his nan too. The nan stays, with honour.",
                    "failure": "Pib swears it wasn't him, so loudly that everyone assumes it was you.",
                }
            ],
            "description": "A proper investigation.",
            "critical_success": "You crack the case: it was your oldest friend, who was recording her at Christmas. The whole group gets sentimental and swaps stories.",
            "success": "You find who did it, and they quietly enjoy the attention. The nan stays, with honour.",
            "mild_success": "You narrow it down to two suspects and a very suspicious cousin. Everybody enjoys the drama.",
            "mild_failure": "You accuse the wrong friend, who sulks until dessert.",
            "failure": "Your investigation is mocked in the group chat. A detective emoji becomes your nickname.",
            "critical_failure": "You accuse the nan's own grandchild, who is not amused. Somebody makes a poster of your face captioned 'WRONG'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Leave it alone",
            "description": "Let the chaos play.",
            "critical_success": "The weekend soundtrack becomes the best you have ever had. Everyone swears the nan is lucky.",
            "success": "Nobody complains, and the hymns turn out to be perfect for the washing-up.",
            "mild_success": "It is a strange weekend with a strange soundtrack, and oddly pleasant.",
            "mild_failure": "The shanty comes on three times in a row. You start humming it in the shops.",
            "failure": "You are stuck with the nan on repeat all weekend. You can now recite the second verse.",
            "critical_failure": "The shanty gets stuck in your head for a fortnight. You hum it at a funeral.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
