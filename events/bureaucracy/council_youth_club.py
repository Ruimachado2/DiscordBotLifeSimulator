# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_youth_club [bureaucracy/after_council_youth_club.py]: speak_up_for_it on a win (in 2 to 8 days)
#   after_council_youth_club_badly [bureaucracy/after_council_youth_club_badly.py]: speak_up_for_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The youth club consultation

EVENT = {
    "id": "council_youth_club",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Save the Youth Club?",
    "description": "The council wants to close the youth club and turn it into 'a flexible space'. There's a public meeting tonight, with squash and a ping-pong table that has one leg on a phone book.",
    "options": [
        {
            "label": "Speak up for it",
            "description": "Stand up, clear your throat.",
            "critical_success": "You speak so well that the councillors vote on the spot to keep it, and somebody cries into the squash.",
            "success": "The council agrees to keep it for another year. You're thanked by name.",
            "mild_success": "It's saved on Tuesdays only. Still, Tuesdays.",
            "mild_failure": "You make a good start, forget what you were saying and finish on the subject of biscuits. The club gets one evening a month.",
            "failure": "You're cut off at two minutes by a bell. The minutes record you as 'a person, speaking'.",
            "critical_failure": "You stand up, knock over the squash and soak the whole planning committee. The vote is taken damply and quickly.",
            "checks": {"social": 1},
            "conduct": "kind",
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Start a petition",
            "description": "A clipboard and a biro on a string.",
            "critical_success": "You get more names than the town has people. The council decides not to ask questions and keeps the club.",
            "success": "Pages of signatures land on Mayor {mayor}'s desk. The club stays.",
            "mild_success": "You get a respectable page and a half. The council promises to 'look again'.",
            "mild_failure": "Most of the names are cartoon characters. The council counts the real ones, which is eleven.",
            "failure": "The biro is taken on the first doorstep and the petition goes nowhere.",
            "critical_failure": "A goose eats the petition on the town hall steps while Mayor {mayor} watches.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "intelligence": "+XS"},
        },
        {
            "label": "Play ping-pong until they give in",
            "description": "A protest you can enjoy.",
            "critical_success": "The rally lasts so long the councillors start taking sides. They can't bring themselves to close anything.",
            "success": "You play all evening. It's hard to shut a room that's plainly in use.",
            "mild_success": "You last until the caretaker wants to lock up. A point has nearly been made.",
            "mild_failure": "The ball goes in Mayor {mayor}'s tea. Mayor {mayor} takes it well, but takes the ball.",
            "failure": "The table folds up mid-rally with your fingers in it.",
            "critical_failure": "Your smash breaks the last window, and the council lists the building as unsafe.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
        {
            "label": "Stay for the squash",
            "description": "Listen. Nod. Drink.",
            "critical_success": "You end up beside Mayor {mayor} at the jug, mention the club once, quietly, and that does it.",
            "success": "A very pleasant evening. You learn how the town hall actually decides things.",
            "mild_success": "The squash is weak but free.",
            "mild_failure": "You nod at the wrong moment and are counted as voting for the flexible space.",
            "failure": "Ninety minutes on the word 'flexible'. You never want to hear it again.",
            "critical_failure": "You doze off and wake up as secretary of the Flexible Space Working Group.",
            "effects": {"intelligence": "+S"},
        },
    ],
}
