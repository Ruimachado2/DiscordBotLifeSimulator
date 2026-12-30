# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_proposal [relationships/after_rel_proposal.py]: not_yet on a win (in 2 to 8 days), if its conditions hold
#   rel_wedding_day [relationships/wedding_day.py]: any option except not_yet on a win (in 5 days), if its conditions hold
# --- End of story links ---

# The Proposal

EVENT = {
    "id": "rel_proposal",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "dating"},
    "weight": 6,
    "title": "The Proposal",
    "description": (
        "You've been together a while now. You catch yourself looking at "
        "rings in shop windows. {partner} catches you too, and pretends "
        "not to.\n\n"
        "Is it time to pop the question? And if so, how do you top every "
        "proposal video on the internet?"
    ),
    "options": [
        {
            "label": "Hot-air balloon at sunrise",
            "description": "Romantic. Expensive. Windy.",
            "critical_success": "At sunrise you kneel, they say yes, and the geese spell out 'congratulations'. The balloon pilot weeps. The farmers below applaud.",
            "success": "The sun rises, you kneel, they say yes, and a flock of geese flies past in a heart shape. Probably a coincidence.",
            "mild_success": "They say yes, but you're both so airsick that the photos are mostly of you leaning over the side. It's still a yes.",
            "mild_failure": "The balloon lands in a cow field before you can ask. You propose among the cows. {partner} says 'not here, not like this'.",
            "failure": "The balloon drifts into the next county. You propose in a field to a confused farmer. {partner} says 'maybe later'.",
            "critical_failure": "The balloon drifts out to sea and lands on a ferry. {partner} spends the crossing being sick and says 'we'll talk about this later'.",
            "checks": {"happiness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "-M", "happiness": "+L", "stress": "-S"},
            "standing": {"critical_success": {"geese": "+1"}},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5},
        },
        {
            "label": "Ring in a slice of cake",
            "description": "A classic for a reason.",
            "critical_success": "They find the ring on the first bite and say yes, and the waiter brings out a second cake on the house. The whole restaurant cheers.",
            "success": "They find the ring, scream, and say yes with a mouth full of sponge. Perfect.",
            "mild_success": "They say yes, after biting down on the ring and chipping a tooth. The dentist offers you a discount on the wedding smile.",
            "mild_failure": "They find the ring with their tongue and spit it into a napkin, which the waiter throws away. They say 'find it first, then ask'.",
            "failure": "They eat the ring. The proposal moves to the hospital. They say 'ask me again when this is over'.",
            "critical_failure": "They swallow the ring, then you swallow the spare you brought as backup. You share an X-ray. 'Not yet,' they say, from the next bed.",
            "checks": {"social": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5},
        },
        {
            "label": "Organise a flash mob",
            "description": "Forty strangers. One dance. One question.",
            "critical_success": "The flash mob is flawless, a brass band joins in uninvited and the whole park sings. They say yes before you've finished kneeling.",
            "success": "The flash mob is flawless. A passing news crew films it. They say yes, and the crowd throws confetti.",
            "mild_success": "Only half the flash mob turns up, out of step, but {partner} laughs so hard they say yes through tears.",
            "mild_failure": "The flash mob starts early while {partner} is off buying a coffee. By the time they're back, everyone has gone home.",
            "failure": "Half the flash mob goes to the wrong park. The other half is just you and a man called Malcolm, doing the robot.",
            "critical_failure": "The flash mob surrounds the wrong person, who says yes. {partner} is invited to the wedding as a guest.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "-S", "happiness": "+L", "social": "+M"},
            "sets": {"partner": "married"},
            "followup": {"event": "rel_wedding_day", "in_days": 5},
        },
        {
            "label": "Not yet",
            "description": "There's no rush.",
            "critical_success": "{partner} surprises you with a weekend away to celebrate 'nothing in particular'. It's the best nothing you've ever had.",
            "success": "You enjoy things as they are. A week later they bring you breakfast in bed, for no reason at all.",
            "mild_success": "Things are lovely, though {partner}'s family keep sending you pictures of rings 'by accident'.",
            "mild_failure": "{partner} spots the ring box in your sock drawer. You say it's earrings. They don't believe you, but they let it go.",
            "failure": "They saw the ring browser history. They are a little hurt that you're 'not sure'.",
            "critical_failure": "You hide the ring in a plant pot. {partner} repots the plant. There is a long silence.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
