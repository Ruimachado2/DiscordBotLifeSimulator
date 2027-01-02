# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_pothole [bureaucracy/after_council_pothole.py]: fill_it_in_yourself on a loss (in 2 to 8 days)
#   after_council_pothole_well [bureaucracy/after_council_pothole_well.py]: fill_it_in_yourself on a win (in 2 to 8 days)
# --- End of story links ---

# The Council Pothole

EVENT = {
    "id": "council_pothole",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council's Favourite Pothole",
    "description": "There's a pothole at the end of your road that's now big enough to have a tide. The council has put one cone in it. You can just see the tip.",
    "options": [
        {
            "label": "Report it properly",
            "description": "There's a form. There's always a form.",
            "critical_success": "It's filled by teatime. The council sends a photograph of the finished job and a thank-you signed by three people.",
            "success": "A man in an orange jacket arrives within the week and fills it. It's flat, black and lovely.",
            "mild_success": "It's filled, but only the left half. You're told the right half is under review.",
            "mild_failure": "You get a reference number, which is longer than your arm, and half a shovel of gravel.",
            "failure": "The council replies that there's no pothole, as their records show a road.",
            "critical_failure": "Your report is filed under 'ponds'. A heritage officer arrives to protect it.",
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "effects": {"happiness": "+S", "social": "+XS"},
        },
        {
            "label": "Fill it in yourself",
            "description": "A bag of something grey and a lot of optimism.",
            "critical_success": "You do such a neat job that the council quietly adds it to their list of achievements and sends you a certificate.",
            "success": "It holds. People drive over it just to enjoy it.",
            "mild_success": "It holds for now, though there's a perfect print of your shoe in the middle.",
            "mild_failure": "It sets into a small hill. Cyclists are not happy.",
            "failure": "The first lorry throws your filling over a passing vicar.",
            "critical_failure": "You've sealed the cone in for ever. The council writes to ask for it back, by name.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
        {
            "label": "Plant flowers in it",
            "description": "If it's staying, it may as well look nice.",
            "critical_success": "Mayor {mayor} comes to see it. It wins Best Small Garden and nobody dares fill it in.",
            "success": "It bursts into colour. Drivers slow down and steer politely round.",
            "mild_success": "Three pansies survive. It's something.",
            "mild_failure": "A goose moves in and sits among the flowers, daring you.",
            "failure": "A bus takes the lot. You find petals on the number 9 all week.",
            "critical_failure": "The council bills nobody, but sends a stern man to ask you to step away from the highway.",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Walk round it",
            "description": "It's been there this long.",
            "critical_success": "Walking round it, you find a shortcut past a bakery giving away the ends of loaves. Glorious.",
            "success": "You step neatly round it every day and feel quietly skilful.",
            "mild_success": "You miss it most days.",
            "mild_failure": "You forget on the one wet evening that matters. One sock is lost to the deep.",
            "failure": "In you go, up to the shin, in front of a full bus stop.",
            "critical_failure": "You walk round it, badly, and go in. It is much deeper than the paperwork says. The council, finding no response, puts a second cone on top and marks the job as closed.",
            "effects": {"stress": "-S"},
            "deadly": "Fell in a hole in the road and was covered with traffic cones",
        },
        {
            "label": "Move it up the list",
            "key": "member_move_it_up_the_list",
            "description": "Who'd notice? It's only number 4,000.",
            "critical_success": "It's filled by breakfast, the whole road's resurfaced by lunch and the neighbours name the smooth bit after you.",
            "success": "You slide it to the top. A lorry arrives the next morning.",
            "mild_success": "It moves up to line twelve. That's practically tomorrow.",
            "mild_failure": "You move it down by mistake. Line 9,000 has good company.",
            "failure": "Somebody upstairs notices your road jumping the queue. There's a note on your desk.",
            "critical_failure": "You move the pothole, not the job. There's now one outside Ms Hartigan's house.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+2",
                },
                "success": {
                    "neighbours": "+1",
                },
            },
            "critical_failure_effects": {"social": -20, "stress": 20},
        },
    ],
}
