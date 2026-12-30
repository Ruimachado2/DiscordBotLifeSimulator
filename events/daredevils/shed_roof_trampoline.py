# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_shed_roof_trampoline [daredevils/after_dare_shed_roof_trampoline.py]: tell_next_door on a loss (in 2 to 8 days)
#   after_dare_shed_roof_trampoline_well [daredevils/after_dare_shed_roof_trampoline_well.py]: tell_next_door on a win (in 2 to 8 days)
# --- End of story links ---

# Jumping from the shed roof onto the trampoline. Then the next garden.

EVENT = {
    "id": "dare_shed_roof_trampoline",
    "faction": "neighbours",
    "title": "Shed Roof, Trampoline, Glory",
    "description": (
        "There's a trampoline in next door's garden and a shed in yours, and someone has "
        "worked out that if you jump from one to the other you'd go very high indeed. The "
        "shed roof is felt and slightly rotten. The trampoline has a hole in it.\n\n"
        "{name}'s mates are already on the shed, egging each other on."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Jump and do a flip",
            "description": "If you're doing it, do it properly.",
            "critical_success": "A double flip and you land on your feet in the paddling pool. Your mates carry you round the garden.",
            "success": "A clean flip, a big bounce and a soft landing on the lawn. Hero.",
            "mild_success": "Half a flip and a landing on your bottom, but on the trampoline. It counts.",
            "mild_failure": "You land on the edge of the trampoline and are flung into the rosebush.",
            "failure": "You find the hole in the trampoline. The ground underneath is hard.",
            "critical_failure": "You clear the trampoline, the fence, and the next fence.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Overshot the trampoline from the shed roof",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Just a straight jump",
            "description": "No tricks. Feet first. Pray.",
            "critical_success": "Perfect bounce. You go so high you see the sea. Lovely.",
            "success": "You land in the middle and bounce happily. Thrilling and painless.",
            "mild_success": "A bit off-centre, but you stay on. Your knees shake for an hour.",
            "mild_failure": "The shed roof gives way as you jump. You end up in the shed with the lawnmower.",
            "failure": "The shed roof gives way and you fall through it onto the wheelbarrow.",
            "critical_failure": "The shed collapses with all of you on it.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Fell through a rotten shed roof",
        },
        {
            "label": "Be the spotter",
            "description": "Stand by the trampoline and catch anyone who misses.",
            "critical_success": "You catch two mates in mid-air. They say you saved their lives. They might be right.",
            "success": "You catch one wobbly landing. Everyone agrees you were the real hero.",
            "mild_success": "You half-catch someone. You both fall over, but softly.",
            "mild_failure": "Someone lands on you. You're the crash mat now.",
            "failure": "Three people land on you in a row.",
            "critical_failure": "You're flattened, and someone films it for the internet.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Tell next door",
            "description": "It's their trampoline. They should know.",
            "critical_success": "Next door is delighted, brings out lemonade and a proper ladder, and everyone has a safe, brilliant afternoon.",
            "success": "Next door makes everyone get down. Annoying, but nobody dies.",
            "mild_success": "Next door shouts a bit. Everyone gets down. You're a bit unpopular.",
            "mild_failure": "Your mates call you a grass all week.",
            "failure": "Next door blames you for the whole thing.",
            "critical_failure": "Next door joins in and breaks his leg. Somehow this is your fault.",
            "text_variants": [
                {
                    "conditions": {"flags": ["rival_neighbour"], "cast": {"rival": "met"}},
                    "success": "Next door is {rival}. They make everyone get down and enjoy it far too much. Nobody dies.",
                    "failure": "Next door is {rival}, who has been waiting for this. You're blamed for the whole thing, with diagrams.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
