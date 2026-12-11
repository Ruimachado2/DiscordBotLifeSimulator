# Locked In with a Stranger

EVENT = {
    "id": "date_escape_room",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Locked In with a Stranger",
    "description": (
        "For a first date, you suggested an escape room. Your date, "
        "Persimmon, has taken it extremely seriously: tactical vest, head "
        "torch, and a laminated plan.\n\n"
        "Ten minutes in, the owner pops his head round the door and says "
        "he's lost the key. Also the room is slowly filling with "
        "inflatable ducks. That part is apparently 'normal'."
    ),
    "options": [
        {
            "label": "Solve the puzzles together",
            "description": "Teamwork makes the duck dream work.",
            "success": "You crack the final code with three seconds to spare and burst out in a flood of rubber ducks. Persimmon declares you their 'mission partner for life'.",
            "failure": "You solve every puzzle, but they all just open more puzzles. You emerge six hours later, older and wiser, both of you named in the owner's will.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Break down the door",
            "description": "Puzzles are for people with patience.",
            "success": "You shoulder-charge the door and it flies open. Persimmon is so impressed they slow-clap for a full minute.",
            "failure": "You charge the wrong wall. It was cardboard. You fall into the next room, interrupting someone's very emotional wedding proposal.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+M"}
        },
        {
            "label": "Hold a romantic duck picnic",
            "description": "Embrace the ducks. Make it a date.",
            "success": "You arrange the ducks into a heart and share the snacks from Persimmon's vest. It's the most charming evening either of you has ever had.",
            "failure": "The ducks keep coming. Your picnic is buried. Persimmon has to dig you out using the laminated plan as a shovel.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Let Persimmon lead",
            "description": "They brought a head torch. Trust the head torch.",
            "success": "Persimmon is a genius. They find a hidden lever in four minutes. You just stand there looking attractive and it works out brilliantly.",
            "failure": "Persimmon's plan involves you being lowered into a vent on a rope made of shoelaces. You get stuck. The ducks look on, judging.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"stress": "-M", "social": "+S"}
        }
    ]
}
