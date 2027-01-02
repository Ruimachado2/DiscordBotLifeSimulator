# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_gap_year_goat [travel_mishaps/gap_year_goat.py]: hire_the_goat_as_a_guide on a win (in 8 to 20 days)
# --- End of story links ---

# Follows the goat that ate your passport coming home with you (travel_gap_year_goat).

EVENT = {
    "id": "travel_goat_takes_charge",
    "title": "The Goat Starts a Tour Company",
    "description": "The goat from the mountain, the one that ate your passport and then followed you home, has printed leaflets. 'GOAT TOURS: SEE YOUR OWN TOWN.' There's a queue outside. It has your sunglasses on again, and it wants you to carry the bags.",
    "stages": ["young_adult", "adult"],
    "conditions": {"pets": {"min": 1}},
    "once": True,
    "after": {
        "event": "travel_gap_year_goat",
        "outcome": "win",
        "in_days": [8, 20],
        "option": "hire_the_goat_as_a_guide",
    },
    "options": [
        {
            "label": "Be its assistant",
            "description": "It knows the business. You know roads.",
            "critical_success": "The goat shows people a secret waterfall behind the bus depot. Five stars. It splits the takings with you, mostly fairly.",
            "success": "You have a lovely day of walking and the tips are good. The goat only eats one map.",
            "mild_success": "The tour visits three hedges. Everyone says they were very good hedges.",
            "mild_failure": "The goat leads the group into a garden centre and won't leave.",
            "failure": "The goat eats a tourist's passport, just like it ate yours. You're the one who has to explain.",
            "critical_failure": "The goat leads everybody up the church roof, looks at you meaningfully and goes home.",
            "effects": {"money": "+M", "fitness": "+M"},
            "checks": {"fitness": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Get it a proper licence",
            "description": "This time, the paperwork gets done before the eating.",
            "critical_success": "The council licenses the goat, photograph and all. It gets a lanyard and you get a manager's fee for life. Well, for a bit.",
            "success": "The licence comes through. The goat frames it, then eats the frame.",
            "mild_success": "The council gives it a provisional licence, which it must wear round its neck.",
            "mild_failure": "The goat eats the application. Then the spare.",
            "failure": "The council says goats can only guide if accompanied by an adult goat.",
            "critical_failure": "The goat headbutts the licensing officer. You're fined.",
            "effects": {"social": "+S", "money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say no to the goat",
            "key": "put_your_foot_down",
            "description": "You remember what happened to the backpack.",
            "critical_success": "The goat considers this, retires from business and spends its days resting its chin on your knee. Best of all outcomes.",
            "success": "It sulks, then gives up and goes back to eating the hedge.",
            "mild_success": "It closes the company but keeps the sunglasses.",
            "mild_failure": "It runs tours anyway, from the back garden, after dark.",
            "failure": "It eats your shoes, one at a time, while looking at you.",
            "critical_failure": "It gets on a bus and is away four days. It comes back with a second goat's hat.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
