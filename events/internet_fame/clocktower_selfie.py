# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_clocktower_selfie [internet_fame/after_net_clocktower_selfie.py]: post_a_nice_picture_of_a_duck_instead on a loss (in 2 to 8 days)
#   after_net_clocktower_selfie_well [internet_fame/after_net_clocktower_selfie_well.py]: post_a_nice_picture_of_a_duck_instead on a win (in 2 to 8 days)
# --- End of story links ---

# The Clock Tower Selfie

EVENT = {
    "id": "net_clocktower_selfie",
    "faction": "council",
    "stages": ["teen", "young_adult"],
    "title": "The Clock Tower Selfie",
    "description": (
        "A rival influencer has just posted a selfie from the top of the "
        "town hall clock tower. It has 400,000 likes. The comments say nobody "
        "will ever top it.\n\n"
        "The clock tower has a minute hand the size of a canoe. It's 2:55. In five minutes the bells will go."
    ),
    "options": [
        {
            "label": "Sit on the minute hand",
            "description": "For the ultimate shot.",
            "critical_success": "You ride the minute hand to the hour as the bells ring, smiling perfectly. Two million likes. The town makes it a postcard.",
            "success": "You sit on the hand, snap the shot and climb down. You're the new queen or king of the tower.",
            "mild_success": "A wobbly shot, but it counts. Your hair is permanently styled by the wind.",
            "mild_failure": "The bells go off before you've finished and you drop the phone. You climb down deaf and empty-handed.",
            "failure": "The minute hand moves and you slide off onto a ledge. The fire brigade gets you down. Their selfie does better than yours.",
            "critical_failure": "The bells deafen you, the hand spins you, and the pigeons take your phone. You're stuck up there till dinner.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Leaned back for a better angle on the town hall clock",
            "sets": {"flags": ["mood_viral"]},
            "money_lost": {"critical_failure": "-M", "mild_failure": "-M"},
        },
        {
            "label": "Take the selfie from the bell room window",
            "description": "Still high. Much less dangling.",
            "critical_success": "A pigeon photobombs perfectly at the exact moment of the bell. It's a work of art. A gallery prints it.",
            "success": "Great shot, all safety rails attached. Lots of likes.",
            "mild_success": "Decent shot, though a bell rope is up your nose in it.",
            "mild_failure": "The bells go while you're in the bell room. Your ears ring for a whole day.",
            "failure": "The caretaker catches you and locks you in until the police arrive.",
            "critical_failure": "You get stuck in the bell rope and go up and down with the bells for an hour, in front of a crowd.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Photoshop yourself on top",
            "description": "Nobody has to know.",
            "critical_success": "It's so convincing that the rival climbs back up to check. The rival gets stuck. You film the rescue.",
            "success": "Flawless editing. Lots of likes. You never left the sofa.",
            "mild_success": "Pretty good, but one comment says 'why does your arm bend there'.",
            "mild_failure": "People notice you have six fingers. A thread about it trends.",
            "failure": "You forgot to remove the sofa from the background. It's on a clock tower now. Everyone noticed.",
            "critical_failure": "The town council puts up a plaque on the tower in your honour, and then finds out. They take it back down on camera.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Post a nice picture of a duck instead",
            "description": "Ducks always do well.",
            "critical_success": "The duck becomes a global superstar and credits you as its discoverer. You get more likes than the tower.",
            "success": "A lovely duck, lovely likes, and no ladders were involved.",
            "mild_success": "The duck does okay. Ducks always do okay.",
            "mild_failure": "The duck looks furious in every picture.",
            "failure": "The duck bites you for not asking permission.",
            "critical_failure": "The duck has an agent. You're getting a letter.",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
