# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_empty_kitchen [appliance_march/march_empty_kitchen.py]: any option except buy_new_ones, have_a_cold_breakfast_and_think_about_it (next day)
# Always books:
#   march_the_column [appliance_march/march_the_column.py]: any option (next day)
# --- End of story links ---

# Appliances, part two: finding them. Leads to march_the_column.

EVENT = {
    "id": "march_the_trail",
    "title": "Plug Marks",
    "description": "The marks go through the estate, over the level crossing and out on to the old coast road. They aren't alone any more. At every gate, more join in: wheels, castors, little rubber feet.\n\nThere's been one lost knob, a trail of crumbs and a hedge that's been very neatly trimmed by something that was just passing.",
    "followup_only": True,
    "after": [
        {
            "event": "march_empty_kitchen",
            "option": "go_after_them",
        },
        {
            "event": "march_empty_kitchen",
            "option": "work_out_what_the_note_means",
        },
        {
            "event": "march_empty_kitchen",
            "option": "ask_crumbles",
        },
    ],
    "options": [
        {
            "label": "Follow the crumbs",
            "description": "Somebody's crumb tray is open.",
            "critical_success": "The crumbs have been put down on purpose, one every ten paces. Somebody wanted you to come.",
            "success": "Wholemeal, then white, then crumpet. You could follow this one blindfold. There's a hum up ahead.",
            "mild_success": "It's a wavering sort of trail, but it gets there. There's a hum up ahead.",
            "mild_failure": "The crumbs run out half-way. You find the rest of them on your jumper.",
            "failure": "They're biscuit crumbs. They lead to a man having a biscuit. He points up the road.",
            "critical_failure": "So has a gull, followed by all the other gulls. You arrive behind the march in a cloud of them.",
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
        },
        {
            "label": "Take the hoover along",
            "description": "He was in the cupboard. He'd missed it all.",
            "critical_success": "He takes off like a spaniel. You're nearly flying. Every appliance on the road turns round and cheers him.",
            "success": "He's got a nose for it. He strains at the hose the whole way, with his little light on.",
            "mild_success": "You pull him along by the hose. He cheers up when there's gravel.",
            "mild_failure": "He gets as far as his cord will go. You have to go back and unplug him, and then carry him.",
            "failure": "The hoover's hurt that nobody woke him, and drags his flex the entire way. He'll be telling the others.",
            "critical_failure": "The hoover goes ahead of you, eating the trail. All of it. By the time you find them he's too full to speak, and he tells them it was your idea.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "appliances": "+1",
                },
                "failure": {
                    "appliances": "-1",
                },
                "critical_failure": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Flag down a lift",
            "description": "'Follow those white goods.'",
            "critical_success": "You get a lift on a milk float. It says that it was going anyway. You don't think it was the driver who spoke.",
            "success": "A bus driver says that he'd follow a fridge to the end of the line. He does, too.",
            "mild_success": "A lady in a small car takes you most of the way. Her radio keeps sighing.",
            "mild_failure": "You get a lift from an ice cream van. The freezer's restless the entire journey, and so slow.",
            "failure": "The driver wants to know why. You tell him. He lets you out.",
            "critical_failure": "You're picked up by a scrap metal van. He's following them as well. You spend the whole way talking him out of it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Cut across the fields",
            "description": "It's shorter. It's always shorter.",
            "critical_success": "From the hilltop you can see them glinting for a mile. You stop to look, and you're not sorry you did.",
            "success": "You come over the last rise, and there they are below you, all the way down the road.",
            "mild_success": "You come out through a hedge, with a good part of the hedge.",
            "mild_failure": "It's shorter. It's also mostly uphill, both ways.",
            "failure": "The mud takes whatever was on your left foot. You leave the other one behind on principle.",
            "critical_failure": "There's a bull. The bull's following something else, though, and it's a tractor, and it's leaving. You all go together.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-S",
            },
        },
    ],
}
