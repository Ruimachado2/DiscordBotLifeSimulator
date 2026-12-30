# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_young [ambitions/after_ambition_young.py]: weird on a win (in 2 to 8 days)
# --- End of story links ---

# What the life is for: booked the day after the 18th birthday's big
# decision (engine/ambitions.py), and drawn for anyone still without a goal.

from ._dreams import DREAMS, dream_option

EVENT = {
    "id": "ambition_young",
    "min_age": 18,
    "max_age": 39,
    "conditions": {"flags": [f"-ambition_{dream}" for dream in DREAMS]},
    "weight": 6,
    "title": "What Is This Life For?",
    "description": (
        "You're lying on the roof of the bus shelter, looking at the stars and one "
        "suspicious light that keeps changing its mind. It comes to you that you're "
        "allowed to want something. Not for the week. For all of it.\n\n"
        "Whatever you pick, the life will lean that way."
    ),
    "options": [
        dream_option(
            "fortune",
            "Make a fortune",
            "Enough money to stop checking the price of cheese.",
            [
                "You open a savings account that very morning. The bank is running a promotion, and you're its thousandth customer. The pen isn't even on a chain.",
                "You draw up a plan with actual columns. By the weekend you've sold everything in the loft that wasn't nailed down.",
                "You start a coin jar. It's a big jar. You tell everyone about the jar.",
                "You write 'BE RICH' on a sheet of paper and pin it to the wall. The wall is unmoved, but you mean it.",
                "You read a book about money that cost more than you had. It was mainly about waking up early.",
                "You practise signing cheques until your hand cramps. The dream survives. The pen does not.",
            ],
        ),
        dream_option(
            "family",
            "Raise a family",
            "A full table, a loud house, somebody to come home to.",
            [
                "You picture it so clearly that you can hear the arguing over the last potato. It's the happiest sound you've ever imagined.",
                "You tell your mum. She cries, then gives you a casserole dish she's clearly been saving for this.",
                "You start noticing prams. You also start noticing how much prams cost. You still want it.",
                "You tell your little brother that you want a big, noisy family. He asks what's wrong with the one you've got.",
                "You babysit for a neighbour as practice. Everyone survives. Nobody will discuss the curtains.",
                "You announce it to a stranger at the bus stop, who had only asked the time. You still want it. They have decided to walk.",
            ],
        ),
        dream_option(
            "town",
            "Be the pride of the town",
            "A name people say with a nod. Possibly a bench.",
            [
                "You pick up one crisp packet, and three people see you do it. By teatime the story involves a river and a child.",
                "You learn everybody's name on your street. It takes a week, and you're given eleven slices of cake.",
                "You join a committee. You don't know what it's for, but neither does the committee.",
                "You start saying good morning to everyone. Some of them cross the road, but it's early days.",
                "You put yourself forward to run the raffle. There is no raffle. There's now an inquiry.",
                "You wave grandly at Mayor {mayor} and knock his hat into the duck pond. He'll remember your name, at least.",
            ],
            standing={"critical_failure": {"council": "-1"}},
        ),
        dream_option(
            "weird",
            "Get to the bottom of this town",
            "The geese. The toasters. The lights. Somebody must know.",
            [
                "You buy a corkboard and a ball of red string. By midnight the string has made a shape. You didn't tell it to.",
                "You start a notebook. On page three you find a note in your own handwriting that says 'warmer'.",
                "You ask the librarian for anything on local oddities. She gives you a very long look and a very short leaflet.",
                "You sit up all night watching a goose. In the morning you realise it was watching you, and taking notes.",
                "You ask around. Everyone says the town's perfectly normal, at exactly the same time.",
                "You shout 'I know what you're up to' at an empty street. Every light goes out, politely, one by one.",
            ],
        ),
        dream_option(
            "adventure",
            "Have a great adventure",
            "Anywhere but the usual bus route.",
            [
                "You run to the edge of town and keep going until the signs are strange to you. You come home at dawn, delighted and very muddy.",
                "You buy a good pair of boots and a map. The map has a corner nobody's filled in.",
                "You pack a bag and leave it by the door, just in case. It makes the whole hallway feel possible.",
                "You get on the wrong bus on purpose. It goes to the depot. The depot's quite nice.",
                "You camp in the garden to toughen up. You're back indoors by ten, on account of a moth.",
                "You climb the big tree in the park for the view, and the fire brigade help you down. They've seen worse, they say. You haven't.",
            ],
        ),
    ],
}
