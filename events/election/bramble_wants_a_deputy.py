# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_polling_day [election/polling_day.py]: any option except concede_to_the_goat_early, call_in_the_dead_vote on a loss (in 4 to 10 days); concede_to_the_goat_early (in 4 to 10 days)
# --- End of story links ---

# The goat won again, and it could use a hand.

EVENT = {
    "id": "election_goat_deputy",
    "faction": "council",
    "title": "Bramble Needs a Deputy",
    "description": "The council clerk calls round, looking tired. Councillor Bramble won, as you may recall, and has since eaten the diary, the agenda and a planning application. 'Somebody has to interpret,' says the clerk. 'You ran against him. You know how he thinks.'",
    "stages": ["adult", "senior"],
    "conditions": {"flags": ["-elected_councillor", "-path_crime"]},
    "once": True,
    "after": [
        {
            "event": "election_polling_day",
            "option": "wait_for_the_count_with_dignity",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "election_polling_day",
            "option": "rally_the_crowd_with_your_slogan",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "election_polling_day",
            "option": "ride_your_good_name",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "election_polling_day",
            "option": "throw_a_victory_parade_before_the_count",
            "outcome": "loss",
            "in_days": [4, 10],
        },
        {
            "event": "election_polling_day",
            "option": "concede_to_the_goat_early",
            "in_days": [4, 10],
        },
    ],
    "options": [
        {
            "label": "Translate for the goat, faithfully",
            "description": "One bleat, one vote.",
            "critical_success": "You and Bramble are a sensation. The council has never made decisions so fast, and it finds you a proper allowance.",
            "success": "You learn that a long bleat means no. The meetings go well.",
            "mild_success": "You manage, mostly by nodding when he does.",
            "mild_failure": "You translate a sneeze as 'approved'. It was a car park.",
            "failure": "He eats your notes and you have to make it up.",
            "critical_failure": "He disagrees with your translation, physically, in the chamber.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"income": "+1", "rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
            "checks": {"intelligence": 1},
        },
        {
            "label": "'Translate' your own policies",
            "description": "He'll never know.",
            "critical_success": "Every one of your campaign promises passes as the goat's idea. Bramble is hailed as a visionary and you don't even mind.",
            "success": "You get the potholes done in the goat's name.",
            "mild_success": "You slip in a new bench.",
            "mild_failure": "Bramble gives you a long, level look.",
            "failure": "The clerk notices that goats don't say 'going forward'.",
            "critical_failure": "Bramble head-butts you in front of the public gallery. He knew.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
            "checks": {"social": 1},
        },
        {
            "label": "Just look after his sash",
            "description": "A modest, useful role.",
            "critical_success": "You keep it so clean that Bramble leaves you a single, uneaten rose. From him, that's a knighthood.",
            "success": "A quiet, gentle job with plenty of fresh air.",
            "mild_success": "He eats only a bit of the sash.",
            "mild_failure": "You lose the sash for an afternoon.",
            "failure": "He eats the sash and blames you.",
            "critical_failure": "He eats the sash while you're wearing it.",
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Say you're done with politics",
            "description": "And with goats.",
            "critical_success": "You walk away and never attend another meeting. You feel a weight leave that you hadn't known was there.",
            "success": "The clerk understands. He looks as if he'd like to come with you.",
            "mild_success": "You say no, then worry about the diary all week.",
            "mild_failure": "Bramble appears outside your window every morning, waiting.",
            "failure": "The paper calls you a sore loser.",
            "critical_failure": "Bramble takes it personally and eats your front hedge.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
