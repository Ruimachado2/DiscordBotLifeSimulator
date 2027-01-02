# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_unicycle_roundabout [daredevils/unicycle_roundabout.py]: practise_in_the_car_park_first on a win (in 2 to 8 days)
# May book:
#   then_dare_unicycle_roundabout [daredevils/then_dare_unicycle_roundabout.py]: teach_someone_else_to_ride on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_unicycle_roundabout, when "practise_in_the_car_park_first" went well.

EVENT = {
    "id": "after_dare_unicycle_roundabout",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_unicycle_roundabout",
        "option": "practise_in_the_car_park_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Carnival Unicyclist",
    "description": "All that **unicycle practice** in the car park has paid off: you can stay on. The town carnival is one unicyclist short, and the organiser has a sequinned waistcoat in your size.",
    "options": [
        {
            "label": "Ride in the parade",
            "description": "Wave and wobble.",
            "critical_success": "You ride the whole route juggling your own hat. The crowd chants your name.",
            "success": "You finish the parade upright and glittering. Children wave.",
            "mild_success": "You walk the steep bits and ride past the judges, which is what matters.",
            "mild_failure": "You wobble into the brass band and lose your place.",
            "failure": "You come off outside the bakery and finish on foot with a sticky bun.",
            "critical_failure": "You ride into the carnival queen's float and take most of the paper flowers with you.",
            "effects": {"happiness": "+L", "fitness": "+S", "stress": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Ask to be paid",
            "description": "Sequins are work.",
            "critical_success": "The organiser pays double for a solo spot and you do it perfectly.",
            "success": "A fair fee, a fine ride and a free toffee apple.",
            "mild_success": "You are paid half in cash and half in raffle tickets.",
            "mild_failure": "The budget is one book of stamps. You take it.",
            "failure": "They give the waistcoat to someone who will ride for free.",
            "critical_failure": "You fall off before the fee is agreed and pay for the waistcoat you ripped.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach someone else to ride",
            "description": "Pass it on.",
            "critical_success": "Your pupil rides beautifully and thanks you from the float with a megaphone.",
            "success": "Your pupil manages the whole parade. You feel like a wise old master.",
            "mild_success": "Your pupil rides ten yards, which you both treat as a triumph.",
            "mild_failure": "Your pupil has no balance and many complaints.",
            "failure": "You demonstrate how not to do it, very convincingly.",
            "critical_failure": "Your pupil rides off down the ring road and you have to chase them in the sequins.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
