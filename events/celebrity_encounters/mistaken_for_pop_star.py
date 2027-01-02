# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_mistaken_pop_star [celebrity_encounters/after_celeb_mistaken_pop_star.py]: tell_the_truth on a loss (in 2 to 8 days)
#   after_celeb_mistaken_pop_star_well [celebrity_encounters/after_celeb_mistaken_pop_star_well.py]: tell_the_truth on a win (in 2 to 8 days)
# --- End of story links ---

# You Are Not Kaz Moonbeam

EVENT = {
    "id": "celeb_mistaken_pop_star",
    "title": "You Are Not Kaz Moonbeam",
    "description": (
        "You walk out of the supermarket wearing sunglasses and a sparkly scarf, and a crowd of 2,000 screaming fans thinks you are the world-famous pop star Kaz Moonbeam.\n\nA very long car pulls up. A man with a headset pushes you inside and says the stadium show starts in twenty minutes."
    ),
    "options": [
        {
            "label": "Perform the show",
            "description": "How hard can being a pop star be?",
            "critical_success": "'Baked Beans of Love' becomes the biggest song in history. The real Kaz calls to ask for a duet and you get a gold disc.",
            "success": "You loudly sing a song that you make up on the spot, called 'Baked Beans of Love'. The crowd goes wild. It is the number one song by Tuesday.",
            "mild_success": "The crowd loves your song, but you only know one, so you sing it eleven times. By the end they know all the words.",
            "mild_failure": "Your voice cracks on the high note and the stadium goes quiet. A few people wave their lighters because they feel sorry for you.",
            "failure": "You forget there's a hidden door in the stage floor. You vanish in the middle of the song and appear forty minutes later in the food tent, holding a sausage roll.",
            "critical_failure": "You fall off the stage and the crowd passes you over their heads, out of the stadium, into a taxi and home. Nobody notices you've gone.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+L", "money": "+XS", "stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "celeb_rock_legend_gig", "option": "play_the_tambourine"}
                        ]
                    },
                    "success": "You've already played a concert with Grizzle Thornbury. You walk out, make up 'Baked Beans of Love' and the stadium goes wild. It is number one by Tuesday.",
                    "mild_success": "Grizzle always said one song is enough if you mean it. You sing yours eleven times.",
                    "failure": "Grizzle never told you about hidden doors. You vanish in the middle of the song and appear in the food tent, holding a sausage roll.",
                },
            ],
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Move your lips and let others sing",
            "key": "mime_and_let_backup_do_it",
            "description": "Wave a lot. Point at the crowd.",
            "critical_success": "Your wild arm waving becomes a dance that the whole country copies. Experts call it genius and you get paid twice by mistake.",
            "success": "You wave your arms in time for two hours. Experts call it 'a bold new style'. You're paid with a cheque for a huge amount.",
            "mild_success": "The pretend singing goes fine, but you lose your sunglasses in the middle and keep your eyes shut for the rest of the show.",
            "mild_failure": "You keep waving at the crowd during a slow, sad song. The other singers give each other looks. Some people boo a little.",
            "failure": "The music jumps to a recording of someone reading bus timetables. You keep moving your lips anyway. 'The 47 to Little Puddington' becomes the hit song of the summer.",
            "critical_failure": "The music changes to your own voicemail message. People all over the world share your phone number. You change it twice by Friday.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
            "critical_failure_effects": {"stress": 40},
        },
        {
            "label": "Tell the truth",
            "conduct": "honest",
            "description": "'I'm just here for milk.'",
            "critical_success": "The manager laughs so hard that you get VIP tickets, a backstage pass and a year's supply of milk signed by the real Kaz.",
            "success": "The manager panics, then laughs, then gives you VIP tickets and a lift home. The real Kaz signs your milk.",
            "mild_success": "They believe you, but still make you sign 200 autographs first. You sign every one of them 'Not Kaz'.",
            "mild_failure": "They believe you, eventually, then drop you at the wrong supermarket on the other side of town.",
            "failure": "Nobody believes you. The crowd thinks it's part of the show. They carry you to the stage on their shoulders, still holding your milk.",
            "critical_failure": "You're pushed on stage and announce you're only here for milk. It becomes the tour slogan, on every T-shirt. You never see a penny.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Change places with the real Kaz",
            "key": "swap_places_with_the_real_kaz",
            "conduct": "kind",
            "description": "She looks tired. She'd love a day off.",
            "critical_success": "Kaz loves doing your washing, you love the stadium, and you agree to swap every summer. You even get matching jackets.",
            "success": "The real Kaz Moonbeam spends the day doing your laundry and loving it. You headline the stadium. Everyone wins.",
            "mild_success": "The swap works, but Kaz shrinks all your jumpers and you forget the words to the third song. Still a great day.",
            "mild_failure": "Kaz enjoys your life a bit too much and swaps back a week late. Your neighbours now prefer Kaz.",
            "failure": "Kaz loves your normal life so much she won't swap back. She now lives in your home and your mum likes her more than you.",
            "critical_failure": "Kaz moves into your home, takes your sofa and your friends, and the fans decide you're the impostor. Which, to be fair, you are.",
            "conditions": {"social": {"min": 55}},
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+L", "social": "+M", "stress": "+S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
        },
    ],
}
