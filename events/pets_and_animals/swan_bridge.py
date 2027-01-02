# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_swan_toll [pets_and_animals/swan_toll.py]: report_it_to_the_council on high failure (in 5 to 12 days)
# May book:
#   pet_swan_stocktake [pets_and_animals/swan_stocktake.py]: get_a_job_in_the_gift_shop on a win (in 4 to 12 days)
# --- End of story links ---

# The council funded the swan.

EVENT = {
    "id": "pet_swan_bridge",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Swan's New Premises",
    "after": {
        "event": "pet_swan_toll",
        "option": "report_it_to_the_council",
        "outcome": "failure",
        "in_days": [5, 12],
    },
    "description": "The money for it has arrived. The swan's toll booth on the footbridge now has two floors, a window box and a gift shop. A sign says the price to cross has gone up to ONE CRUST, BUTTERED.",
    "options": [
        {
            "label": "Pay the buttered crust",
            "description": "Some fights aren't worth it.",
            "critical_success": "The swan is so touched by how good the butter is that you're given a free pass for life and a share of the gift shop money.",
            "success": "The barrier lifts. The swan nods, as to a valued customer.",
            "mild_success": "It's only margarine. You're let through with a hard look.",
            "mild_failure": "You butter the wrong side.",
            "failure": "It's now two crusts.",
            "critical_failure": "The swan inspects your butter and confiscates your whole loaf.",
            "effects": {"stress": "-S", "money": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Get a job in the gift shop",
            "description": "If you can't beat it.",
            "critical_success": "You're so good that the swan makes you manager, weekends only, paid in coins it has collected from tourists.",
            "success": "A pleasant shift selling tiny swans.",
            "mild_success": "You're paid partly in crusts.",
            "mild_failure": "You give the wrong change to a goose.",
            "failure": "You're sacked by honk.",
            "critical_failure": "You break the window box and owe for it.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wade across instead",
            "description": "Free, and wet.",
            "critical_success": "You wade so gracefully that the swan applauds and joins you.",
            "success": "Wet ankles, clean conscience.",
            "mild_success": "You're damp to the waist.",
            "mild_failure": "You go in to the chin.",
            "failure": "The swan has a second booth midstream.",
            "deadly": "Sat on by a swan in the deepest part of the river",
            "critical_failure": "The swan breaks off work to sit on your head, halfway across, where it's deep. It doesn't get up until the end of its shift. You don't get up at all.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
    ],
}
