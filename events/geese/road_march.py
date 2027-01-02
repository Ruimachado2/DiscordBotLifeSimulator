# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   road_remember [geese/road_remember.py]: honk_your_horn_of_a_voice_and_barge_through (in 5 to 12 days)
#   road_sign [geese/road_sign.py]: wait_with_your_head_bowed on a win (in 2 to 6 days)
# --- End of story links ---

# Traffic: the geese are crossing, in column.

EVENT = {
    "id": "geese_road_march",
    # Drawn often: several stories branch from it.
    "weight": 10,
    "title": "The Geese Are Crossing",
    "description": "A long line of geese is crossing the main road, three side by side and in no hurry. Traffic has stopped in both directions. A goose holding a stop sign stares at anyone who so much as shuffles.\n\nYou need to be on the other side.",
    "options": [
        {
            "label": "Wait with your head bowed",
            "description": "They notice manners.",
            "critical_success": "The goose with the sign lowers it, stops all the geese and waves you through the middle. Drivers clap. You have never felt so important.",
            "success": "You wait nicely. The sign-holder gives you a slow nod, which people will tell you is very rare.",
            "mild_success": "You wait ages. A goose at the back glances at you, which may count for something.",
            "mild_failure": "You bow a bit too low and drop your shopping. The geese wait for you to pick it up, making annoyed noises.",
            "failure": "You bow to the wrong goose. The one in charge has seen it and is not pleased.",
            "critical_failure": "Your bow is taken as a sarcastic one. The column marches round the roundabout again, just to make you wait.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "March along with them",
            "description": "When with geese, honk.",
            "critical_success": "You march so well that they give you the stop sign. You hold up a lorry with great dignity.",
            "success": "You keep perfect time all the way across. A goose behind you honks approval.",
            "mild_success": "You make it across, half a beat out. The geese pretend not to notice.",
            "mild_failure": "You tread on a webbed foot halfway over. Apologising takes the rest of the morning.",
            "failure": "You're marched past your turning, past the park and nearly to the next village.",
            "critical_failure": "You break ranks. The whole column stops, turns and escorts you back to where you started, hissing.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
        {
            "label": "Honk loudly and push through",
            "key": "honk_your_horn_of_a_voice_and_barge_through",
            "description": "You have places to be.",
            "critical_success": "You stride through so boldly that the column parts in sheer surprise. Nobody has ever tried it before. Several people take notes.",
            "success": "You're across before they've worked out what happened. They won't forget it, though.",
            "mild_success": "You get across with one shoe. The geese keep the other.",
            "mild_failure": "A goose takes your sleeve and doesn't let go until the column has passed.",
            "failure": "You're chased the length of the high street in front of everyone you know.",
            "deadly": "Barged through a marching column of geese and was marched over",
            "critical_failure": "The column breaks, surrounds you, reads out your offence and then carries out the sentence, which is to be marched over. There are a great many of them, and they go round twice.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "conduct": "selfish",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -20, "stress": 20},
        },
        {
            "label": "Take the long way round",
            "description": "Nobody is offended by a detour.",
            "critical_success": "The long way goes past a stall giving away free plums. The best decision of your week.",
            "success": "A pleasant stroll, and not a beak in sight.",
            "mild_success": "It's a long way round, but you get there in one piece.",
            "mild_failure": "The long way has a second column of geese on it.",
            "failure": "You get thoroughly lost and arrive with blisters.",
            "critical_failure_effects": {"stress": 25},
            "critical_failure": "The long way goes through the place where the geese meet, right while they're checking who's there.",
            "difficulty": "easy",
            "effects": {"fitness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
