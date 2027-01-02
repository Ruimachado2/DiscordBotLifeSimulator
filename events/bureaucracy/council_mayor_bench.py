# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_mayor_bench [bureaucracy/after_council_mayor_bench.py]: raise_the_matter_of_the_drains on a win (in 2 to 8 days)
#   after_council_mayor_bench_badly [bureaucracy/after_council_mayor_bench_badly.py]: raise_the_matter_of_the_drains on a loss (in 2 to 8 days)
# --- End of story links ---

# A visit from the mayor

EVENT = {
    "id": "council_mayor_bench",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Mayor Opens a Bench",
    "description": "Mayor {mayor} is opening a new bench, with a ribbon, a chain of office and a brass band of two. The crowd is thin. A woman from the council waves you over to make up numbers.",
    "options": [
        {
            "label": "Cheer loudly",
            "description": "Somebody should.",
            "critical_success": "Your cheer is so good that others catch it. Mayor {mayor} names the bench's left arm in your honour.",
            "success": "Mayor {mayor} beams at you all through the speech.",
            "mild_success": "You cheer in roughly the right places.",
            "mild_failure": "You cheer during the minute's silence for the old bench.",
            "failure": "Your voice cracks. A toddler looks concerned.",
            "critical_failure": "You cheer so suddenly that Mayor {mayor} drops the scissors on Mayor {mayor}'s own foot.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Be first to sit on it",
            "description": "History is there to be sat on.",
            "critical_success": "It's the finest sit of your life, and the photograph hangs in the town hall.",
            "success": "Very comfortable. You're in the paper looking thoroughly at home.",
            "mild_success": "Comfy enough, though the varnish is a bit tacky.",
            "mild_failure": "The varnish is wet. You leave behind a little of your pride and most of the back of your trousers.",
            "failure": "You sit before the ribbon is cut and are moved along by the band.",
            "critical_failure": "The bench wasn't bolted down. You and it go over backwards in front of Mayor {mayor}.",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Raise the matter of the drains",
            "description": "When will you get another chance?",
            "critical_success": "Mayor {mayor} listens, really listens, and the drains are cleared that week. The street is in your debt.",
            "success": "Mayor {mayor} takes a note on a real piece of paper.",
            "mild_success": "Mayor {mayor} says 'leave it with me' and takes your leaflet.",
            "mild_failure": "Mayor {mayor} thinks you said 'trains' and talks about trains.",
            "failure": "The band strikes up every time you open your mouth.",
            "critical_failure": "You're escorted to the back by a man from the council holding a tambourine.",
            "checks": {"social": 1, "stress": -1},
            "conduct": "honest",
            "effects": {"social": "+S", "intelligence": "+S"},
        },
        {
            "label": "Slip away to the buffet",
            "description": "There are sausage rolls.",
            "critical_success": "An entire tray, unguarded. Mayor {mayor} joins you and you split the last one like old friends.",
            "success": "Three sausage rolls and no speeches. Perfect.",
            "mild_success": "One sausage roll, slightly cold.",
            "mild_failure": "You're seen with your mouth full just as they ask you to say a few words.",
            "failure": "The buffet is for after. You're made to put it back.",
            "critical_failure": "You upend the table. Mayor {mayor}'s opening remarks are delivered among the eggs.",
            "effects": {"happiness": "+M"},
        },
    ],
}
