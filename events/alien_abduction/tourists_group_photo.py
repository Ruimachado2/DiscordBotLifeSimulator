# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_second_coach [alien_abduction/second_coach.py]: offer_to_show_them_the_sights on a big win (in 5 to 14 days)
# --- End of story links ---

# Alien tourists ask for a group photo

EVENT = {
    "id": "alien_tourists_group_photo",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Say Cheese, Or Whatever You Have",
    "description": (
        "A coachload of small grey tourists in matching sun visors has gathered "
        "outside the town hall, pointing at the clock and saying 'ooh'. One of them "
        "holds out a slim device and a laminated phrasebook, open at 'Please take our "
        "photo'.\n\n"
        "There are about forty of them. They've lined up by height."
    ),
    "options": [
        {
            "label": "Take the photo, properly",
            "description": "Count to three. Check the edges.",
            "critical_success": "It's the best group photo in the history of the galaxy, and every single one of them is smiling. They name a small moon after you.",
            "success": "The photo comes out perfectly. They clap with all their hands and give you a postcard of their home star.",
            "mild_success": "You take a decent photo, though the tallest one's visor cuts off half the town hall. They seem happy enough.",
            "mild_failure": "Your thumb was in the corner of three shots. They are very polite about it, in a way that makes it worse.",
            "failure": "You take thirty-nine photos, and in every one a different tourist blinks. They go away looking quietly disappointed.",
            "critical_failure": "You drop the device. It bounces down the town hall steps, into a drain and out of sight. Forty small faces watch you without a word.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Jump into the photo",
            "description": "You're a local. Obviously you should be in it.",
            "critical_success": "You end up in the middle, wearing a visor, and your face goes on the front of a tourist brochure on a planet with no name. You're famous somewhere.",
            "success": "They welcome you into the row with a lot of enthusiasm and you get a free visor, which suits you.",
            "mild_success": "You squeeze in at the end. You're half out of the frame, but you do get a visor.",
            "mild_failure": "You jump in, and a gust of wind takes your hat. You are the one blurry thing in a very sharp photo.",
            "failure": "They accept you, but the photo's timer is on a different planet's clock, and it goes off twelve minutes later in the middle of your lunch.",
            "critical_failure": "The photo captures you mid-sneeze. It's taken as a sacred portrait and a crowd gathers to look at it for most of the afternoon.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Offer to show them the sights",
            "description": "There's a roundabout. And a sculpture of a ham.",
            "critical_success": "Your tour is a triumph. They give the roundabout five stars and leave a generous tip in a currency that, bizarrely, works in the shop.",
            "success": "You show them the roundabout, the ham sculpture and the good chip shop. They love all three and tip you.",
            "mild_success": "They like the ham most. They stand in front of it for an hour, and you get a small thank-you.",
            "mild_failure": "The tour goes slowly. They are very interested in every drain cover, and you miss lunch.",
            "failure": "A tourist wanders off and you spend ages finding him in the bakery, happily eating a doughnut with its wrapper.",
            "critical_failure": "The coach leaves without half of them. You spend the evening explaining to the town about the leftovers, who have taken over the bus shelter.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_second_coach",
                                "option": "sell_them_souvenirs",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "This lot have heard about your tea towels. They do the roundabout, the ham and the chip shop, and tip you.",
                    "failure": "They only want tea towels, and you haven't one left. A sulky tour follows.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "alien_rude_crop_circle"}],
                        "not_happened": [
                            {
                                "event": "alien_rude_crop_circle",
                                "option": "mow_it_out",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "They ask to see 'the famous lawn'. Word of your crop circle has travelled. They gasp, blush in unison and tip you handsomely.",
                    "failure": "They only want to see your lawn, and are terribly let down that the rude word has grown out.",
                },
            ],
        },
        {
            "label": "Pretend to be a statue",
            "description": "Freeze. Maybe they'll go.",
            "critical_success": "They are so impressed they take your picture and leave a coin in your hat. You get away with it, and a small tip.",
            "success": "They admire you for a long time, then move on. You stay still for another twenty minutes just in case.",
            "mild_success": "They walk around you twice, and one tourist pokes you. You hold it together, but your leg falls asleep.",
            "mild_failure": "A pigeon lands on your head. The tourists applaud wildly and the pigeon takes a bow.",
            "failure": "They set up a picnic at your feet. You can't move for an hour and a half, and they share their sandwiches only with each other.",
            "critical_failure": "They decide you're an exhibit and put a little plaque by you. It says 'Human, resting'. It's some time before anyone lets you leave.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
