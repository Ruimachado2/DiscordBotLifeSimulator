# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_casing_the_joint [heist/casing_the_joint.py]: any option (next day)
# May book:
#   heist_the_alarm [heist/the_alarm.py]: any option on a loss (next day)
#   heist_the_getaway [heist/the_getaway.py]: any option on a win (next day)
# --- End of story links ---

# The Heist, part four (after heist_casing_the_joint): the night itself.
# Flags from earlier (inside man, safecracker, blueprints) unlock easier
# ways in. Grabbing the marrow leads to heist_the_getaway; a failure sets
# off the alarm and leads to heist_the_alarm.

EVENT = {
    "id": "heist_the_night",
    "title": "Saturday Night",
    "description": (
        "Midnight on the village green. The marquee flaps gently in the breeze. Somewhere "
        "inside, the Golden Marrow glints on its cushion. Mr Throgmorton snores in his "
        "deckchair, whistle on a string round his neck.\n\n"
        "Gary, in a balaclava with a bobble on top, gives you a thumbs up. 'It's go time,' "
        "he whispers, much too loudly."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Drop in through the marquee roof",
            "description": "On a rope. Like in the films. How hard can it be?",
            "critical_success": "You descend like a silk spider, pluck the marrow from its cushion and float back up. Gary weeps at the beauty of it.",
            "success": "You lower yourself in, grab the marrow and climb out. Mr Throgmorton doesn't even stir.",
            "mild_success": "The rope burns your hands and you land in the chutneys, but you've got the marrow.",
            "mild_failure": "You get stuck halfway, dangling over the cabinet. Your phone falls out and sets off the alarm.",
            "failure": "The canvas rips and you crash into the flower arranging. The alarm goes off. No marrow.",
            "critical_failure": "You fall through the roof into the prize-winning trifle. Every light on the green comes on. No marrow, lots of custard.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "deadly": "Fell through a marquee roof into a prize-winning trifle",
            "sets": {"flags": ["heist_has_marrow"]},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
        },
        {
            "label": "Walk in the front door, bold as brass",
            "description": "Nobody stops someone who looks like they're meant to be there.",
            "critical_success": "You wake Mr Throgmorton, tell him you're 'here for the marrow', and he helps you carry it out. He even holds the door.",
            "success": "You stroll in, pick up the marrow and stroll out. Confidence is everything.",
            "mild_success": "Mr Throgmorton half wakes, mumbles 'evening' and goes back to sleep. You have the marrow.",
            "mild_failure": "Mr Throgmorton wakes up, squints at you and blows his whistle. No marrow.",
            "failure": "You trip on a guy rope in the doorway. The whole marquee wobbles, the alarm goes off. No marrow.",
            "critical_failure": "You walk in through the wrong tent and straight into the police's tombola stall. Whistles everywhere. No marrow.",
            "checks": {"social": 1},
            "conditions": {"flags": ["-heist_suspected"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_opening_night",
                                "option": "play_it_as_rehearsed",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You walk on as if it's opening night, pick up the marrow and exit stage left.",
                }
            ],
        },
        {
            "label": "Dress as a giant prize marrow",
            "description": "Gary's had the costume made. Hide on the table. Wait. Swap.",
            "critical_success": "You lie on the display table so convincingly that a judge awards you a ribbon. Then you swap places with the real marrow and roll out.",
            "success": "Nobody notices one extra marrow. When the coast is clear, you grab the real one and waddle off.",
            "mild_success": "Mr Throgmorton pokes you and says 'firm'. You hold your breath. Later, you leave with the marrow.",
            "mild_failure": "You sneeze. Marrows don't sneeze. The whistle goes. No marrow.",
            "failure": "The costume gets stuck in the doorway. The alarm goes off while you wriggle. No marrow.",
            "critical_failure": "A badger tries to eat you. You scream. Everyone wakes up. No marrow, one badger bite.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_panto_horse",
                                "option": "be_the_back_legs",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the back half of a horse, a whole marrow is luxury. You grab the real one and waddle off.",
                    "failure": "The costume gets stuck in the doorway. A horse, you recall, at least bends in the middle. The alarm goes off. No marrow.",
                }
            ],
        },
        {
            "label": "Use Dennis's key",
            "description": "The inside man unlocks the back flap. Simple.",
            "critical_success": "Dennis's key opens the marquee, the cabinet and, for some reason, the cake tent. You leave with the marrow and a Victoria sponge.",
            "success": "The back flap unzips, you tiptoe in, the marrow is yours. Dennis does a little dance.",
            "mild_success": "The key sticks, but Dennis jiggles it. You get in and out with the marrow.",
            "mild_failure": "It's the wrong key. Dennis tries all forty on his ring. The alarm goes off on number thirty-nine. No marrow.",
            "failure": "Dennis drops the keys in a puddle and swears loudly. Mr Throgmorton wakes. No marrow.",
            "critical_failure": "Dennis's key turns out to be his uncle's, and his uncle is still holding it. No marrow.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "conditions": {"flags": ["heist_inside_man"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
        },
        {
            "label": "Let Mavis crack the trophy cabinet",
            "description": "Crochet hook at the ready.",
            "critical_success": "Mavis opens the cabinet in four seconds without putting down her knitting. You have the marrow. She's finished a scarf.",
            "success": "A click, a creak, and the cabinet swings open. Mavis passes you the marrow. 'Lovely,' she says.",
            "mild_success": "It takes Mavis twenty minutes and a short nap, but the cabinet opens. You have the marrow.",
            "mild_failure": "Mavis opens the cabinet, then the fire alarm, by mistake. No marrow.",
            "failure": "Mavis's hearing aid whistles at the exact pitch of the alarm, setting it off. No marrow.",
            "critical_failure": "Mavis picks the lock, then picks your pocket, then sets off every alarm on the green. No marrow.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "conditions": {"flags": ["heist_safecracker"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
        },
        {
            "label": "Follow the blueprints to the blind spot",
            "description": "There's a gap between the tent pegs nobody watches.",
            "critical_success": "The blueprints are perfect. You slip through the blind spot, lift the marrow and leave a single white glove. Classy.",
            "success": "You follow the map peg by peg and slip in unseen. The marrow is yours.",
            "mild_success": "The map is a bit off, so you crawl under the jam table. You come out sticky, but with the marrow.",
            "mild_failure": "You read the blueprints upside down and crawl into the tombola. The alarm goes off. No marrow.",
            "failure": "The blind spot has a goose in it. The goose is not a fan. The alarm goes off. No marrow.",
            "critical_failure": "The blind spot turns out to be the judges' tent, mid-meeting. No marrow.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "conditions": {"flags": ["heist_blueprints"]},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}},
            "sets": {"flags": ["heist_has_marrow"]},
            "followup": {"event": "heist_the_getaway", "in_days": 1},
            "failure_followup": {"event": "heist_the_alarm", "in_days": 1},
        },
        {
            "label": "Fold yourself through the gap under the canvas",
            "description": "A letterbox would be roomy.",
            "critical_failure": "You ping back out, straight into Mr Throgmorton's lap. No marrow.",
            "failure": "You get through and can't unfold. The alarm goes off while you try. No marrow.",
            "mild_failure": "Your head is in and the rest won't follow. You bounce, the bell rings. No marrow.",
            "mild_success": "You squeeze in, a bit creased, and out again with the marrow.",
            "success": "You slide under like a letter, take the marrow and slide out. Nothing was disturbed.",
            "critical_success": "You pour yourself in, pour yourself out and leave the cushion plumped. It's the perfect crime.",
            "conditions": {
                "flags": ["mut_rubber_bones"],
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "sets": {
                "flags": ["heist_has_marrow"],
            },
            "followup": {
                "event": "heist_the_getaway",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "heist_the_alarm",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
