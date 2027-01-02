# The Queue Jumper

EVENT = {
    "id": "super_ghost_queue_jumper",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "The Queue Jumper",
    "description": "You've been in the post office queue for thirty-five minutes. A faint figure in a long grey coat has just drifted through the door and positioned itself, quite calmly, at the front.\n\nNobody else has noticed. The clerk is serving it with a very bright smile.",
    "options": [
        {
            "label": "Say something",
            "description": "The queue is for the living, thank you.",
            "critical_success": "The queue erupts in applause. The figure, humiliated, drifts to the back and apologises to everyone individually.",
            "success": "The ghost sighs, drifts to the back and stands behind you, making annoyed noises. The queue respects you.",
            "mild_success": "The ghost moves aside, but it takes a long time and gives you a look.",
            "mild_failure": "Nobody can see the ghost, so they only hear you shouting at nothing. A child takes a video.",
            "failure": "The ghost slowly turns and says 'I've been waiting since 1962'. You feel quite bad.",
            "critical_failure": "The clerk, who is clearly in on it, bans you from the post office for rudeness to a regular.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["manor_ghost_friend"]},
                    "success": "You mention your friends at the manor. The ghost turns pink, as much as a ghost can, and goes to the back.",
                    "failure": "The ghost knows the one at your manor and says it'll report you to it.",
                }
            ],
        },
        {
            "label": "Let it go ahead",
            "description": "It's been there a while.",
            "critical_success": "The ghost is so grateful it leaves a twenty-pound note on the counter, and the clerk gives it to you.",
            "success": "The ghost finishes quickly with a happy shimmer and leaves a warm patch of air. You feel inexplicably generous.",
            "mild_success": "It takes the whole of the clerk's attention for ten minutes. You are quietly proud.",
            "mild_failure": "The ghost sends fourteen very old letters. You wait another quarter of an hour.",
            "failure": "The ghost sends one letter, to an address that no longer exists, and the clerk spends an age finding it.",
            "critical_failure": "The ghost takes the last stamp. There are no more stamps. You walk home in despair.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "money_gained": {"critical_success": 20},
            "text_variants": [
                {
                    "conditions": {"flags": ["haunted"]},
                    "success": "Your own ghost gets off your shoulder and goes with it. You have a whole quiet afternoon, and feel generous.",
                    "failure": "Your ghost queue-jumps as well. Now it's your fault twice.",
                }
            ],
        },
        {
            "label": "Leave and come back later",
            "description": "Avoid the hassle.",
            "critical_success": "You come back an hour later to find the queue is empty, and the clerk gives you a biscuit.",
            "success": "You come back after lunch and breeze through. Calm, easy and quiet.",
            "mild_success": "You come back later and the queue is a little shorter. You feel a bit smug.",
            "mild_failure": "You come back later and the ghost is, somehow, in front of you again.",
            "failure": "You come back to find a longer queue. It also contains the ghost's cousin.",
            "critical_failure": "You come back to find the post office closed for 'unexplained reasons', and it stays closed for a week.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
        {
            "label": "Join it in a chat",
            "description": "It's probably lonely.",
            "critical_success": "You and the ghost chat for forty minutes about stamps. It gives you a perfect tip about a lost tenner under the counter.",
            "success": "The ghost tells you a story about the post office in 1950. It's surprisingly good.",
            "mild_success": "You chat, but it's one-sided and mostly about weather. You don't mind.",
            "mild_failure": "The ghost chats at length about a feud with a postman called Dennis. You hear the whole thing.",
            "failure": "People watch you talking to thin air and the queue gets very quiet around you.",
            "critical_failure": "The ghost asks to come home with you. You say no. It follows you halfway before giving up.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Say you're a friend of Death",
            "description": "He did have tea at yours.",
            "critical_success": "The ghost turns even paler, which is hard for a ghost. It gives you its place, its coins and a promise never to push in again.",
            "success": "'Two sugars,' you say. The ghost knows you really have met him, and goes to the back.",
            "mild_success": "It moves back one place. It's something.",
            "mild_failure": "It says everybody's met him.",
            "failure": "It says he's the one it's been avoiding since 1962, and screams.",
            "critical_failure": "Death comes in to post a parcel and says he's never seen you in his life. Then he winks. Nobody else finds it funny.",
            "conditions": {
                "happened": [
                    {
                        "event": "super_reaper_wrong_door",
                        "option": "invite_him_in_for_a_cuppa",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Give it the shelter stare",
            "description": "You've beaten worse than this.",
            "critical_success": "The ghost blinks, salutes and escorts you to the front itself.",
            "success": "A long silence. It drifts to the back without a word.",
            "mild_success": "A draw. You both reach the counter together.",
            "mild_failure": "It's been dead for decades. It can keep staring for longer than you, all day.",
            "failure": "You stare straight through it and into the clerk, who takes it badly.",
            "critical_failure": "It stares back. You're still seeing it when you shut your eyes.",
            "conditions": {
                "happened": [
                    {"event": "bus_shelter_queue", "option": "stare_her_down", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+M", "social": "+S"},
            "difficulty": "hard",
        },
        {
            "label": "Send it to your side queue",
            "description": "You did start one.",
            "critical_success": "The queue's members take it in, give it a rota and a flask, and it's never pushed in since.",
            "success": "It joins the second queue, at the back, and seems glad to belong.",
            "mild_success": "It joins, but asks to be treasurer.",
            "mild_failure": "The second queue can't see it and let it stand at the front.",
            "failure": "Your own queue says the person who started it shouldn't send them troublemakers.",
            "critical_failure": "The whole second queue follows the ghost to the first one.",
            "conditions": {"happened": [{"event": "post_queue_that_stayed"}]},
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
