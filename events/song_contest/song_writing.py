# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_the_envelope [song_contest/the_envelope.py]: any option except hand_the_envelope_back (next day)
# Always books:
#   song_backing [song_contest/song_backing.py]: any option (next day)
# --- End of story links ---

# Song contest, part two: what kind of song it is (whatever the roll)
# and whether it's any good (song_good). Leads to song_backing.

EVENT = {
    "id": "song_writing",
    "title": "Three Chords and a Deadline",
    "description": "You have a kitchen table, a borrowed keyboard with no F, and until teatime.\n\nThe rules arrive by post. Three minutes at most. No live swans. Nothing that could sound like a threat to Muddle Junction.\n\nWhat is the town's song about?",
    "followup_only": True,
    "faction": None,
    "after": [
        {
            "event": "song_the_envelope",
            "option": "accept_on_behalf_of_the_town",
        },
        {
            "event": "song_the_envelope",
            "option": "ask_what_you_d_be_paid",
        },
        {
            "event": "song_the_envelope",
            "option": "say_you_only_sing_in_the_bath",
        },
    ],
    "options": [
        {
            "label": "A power ballad about bin day",
            "description": "'You Said Tuesday (But You Never Came)'",
            "critical_success": "You play it once with the window open. Every bin on the street has been put out, lovingly, by teatime.",
            "success": "By the second chorus you've got goosebumps. By the third, a neighbour is crying through the wall.",
            "mild_success": "It rhymes 'recycling' with 'cycling'. It's good enough, and people hum it without meaning to.",
            "mild_failure": "The verses are fine. The chorus is just the collection calendar.",
            "failure": "It's four minutes of recycling. You cut one minute, and it was the good one.",
            "critical_failure": "You make yourself cry so hard that the keyboard loses its G as well. What's left is a ballad with gaps.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_good",
                ],
            },
            "choice_sets": {
                "flags": [
                    "song_ballad",
                ],
            },
        },
        {
            "label": "A loud song with a dance",
            "key": "a_stomper_with_a_dance",
            "description": "'Do the Roundabout'. Arms are involved.",
            "critical_success": "By evening four strangers are doing it at the bus stop. One of them is the bus driver.",
            "success": "You try it on the postie. She does the roundabout all the way down the street.",
            "mild_success": "Two steps, one clap and a turn. Even you can do it, mostly.",
            "mild_failure": "It spreads like a cough, and is about as nice.",
            "failure": "The dance needs three arms. The song needed a tune.",
            "critical_failure": "You test the dance in the kitchen and take out the light. The song survives. It shouldn't have.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_good",
                ],
            },
            "choice_sets": {
                "flags": [
                    "song_stomper",
                ],
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "A protest song",
            "description": "'Whose Pothole Is It Anyway?'",
            "critical_success": "It's so good that somebody fills in the pothole. The street carries you round it. The council says it was always going to.",
            "success": "The street is singing it by six o'clock. The council issues a statement about the second verse.",
            "mild_success": "It's short and cross, with a decent whistle in the middle. The street approves and the council doesn't.",
            "mild_failure": "The anger is there. The tune isn't. The council has noticed anyway, and so has the street.",
            "failure": "It has eleven verses and no chorus, like the pothole. The council is hurt. The street likes the idea of it.",
            "critical_failure": "It names names. One of them is yours, by mistake. The council has a copy, and the street can't stop repeating it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_good",
                ],
            },
            "choice_sets": {
                "flags": [
                    "song_protest",
                ],
                "rep": {
                    "council": "-1",
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Let Crumbles write it",
            "description": "It's been humming all week.",
            "conditions": {
                "flags": [
                    "pet_toaster",
                ],
            },
            "critical_success": "You both know it's a classic. The fridge hasn't stopped humming it, and the fridge doesn't like anything.",
            "success": "Crumbles has written a ballad about waiting to be needed. You have to go and stand in the hall.",
            "mild_success": "It's called 'Pop'. It's warm, simple and slightly burnt at the edges.",
            "mild_failure": "It's lovely, but only appliances can hear the chorus. Crumbles is delighted.",
            "failure": "It's a ballad about bread. All of it. Crumbles won't take notes.",
            "critical_failure": "Crumbles presents its song on forty slices of toast. You eat verse two before you understand. It's proud of the rest.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "song_good",
                ],
            },
            "choice_sets": {
                "flags": [
                    "song_ballad",
                ],
                "rep": {
                    "appliances": "+1",
                },
            },
        },
    ],
}
