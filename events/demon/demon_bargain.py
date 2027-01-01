# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   demon_pib_postcard [demon/pib_postcard.py]: rip_up_the_contract on a win (in 10 to 30 days), if its conditions hold
#   demon_small_print [demon/demon_small_print.py]: sign_without_reading_it on a win (in 6 days), if its conditions hold
# --- End of story links ---

# Pib, the mischievous demon (data/demon.py), offers a deal.

EVENT = {
    "id": "demon_bargain",
    "title": "Pib Has a Proposition",
    "description": (
        "Pib is sitting on the end of your bed in a tiny suit, holding a contract "
        "written in glittery red ink. 'A little deal,' he says, 'between friends. "
        "Sign here, here, and here. Ignore that bit.'\n\n"
        "The small print is moving."
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "demon_small_print"}]},
                    "success": "You sign again, even after clause fourteen. Pib is so touched he pays up first. It's a lot of money and he keeps only a small memory.",
                    "failure": "You sign again, after clause fourteen and everything. This time it's the newsletter. There's a feature about you.",
                }
            ],
            "label": "Sign without reading it",
            "description": "Life's too short for small print.",
            "critical_success": "The deal is wonderful. You get a bag of gold and Pib gets 'one sock, to be chosen later'. He chooses an old one.",
            "success": "You get a pile of money. Pib gets 'your third-favourite memory'. You can't remember what it was, so it's fine. For now. He's kept the contract in a very safe drawer.",
            "mild_success": "You get some money. Pib gets naming rights to your next sneeze. It's 'Gerald'.",
            "mild_failure": "The money turns to leaves at midnight. You're still bound to the contract, whatever it says.",
            "failure": "You signed up for Pib's newsletter. It comes every hour. It's mostly about him.",
            "critical_failure": "You've signed your shadow over to Pib. It follows him around now. People notice.",
            "checks": {"happiness": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "followup": {"event": "demon_small_print", "in_days": 6},
            "critical_failure_effects": {"happiness": -35},
        },
        {
            "label": "Read the small print, all of it",
            "description": "With a magnifying glass, and a lawyer's patience.",
            "critical_success": "You find a loophole: if you read it aloud backwards, he has to leave. You do. He goes, sulking, and slams the door.",
            "success": "Clause 47b says he must leave if anyone finds clause 47b. You found it. He leaves, furious.",
            "mild_success": "You find a clause that sends him packing, though it takes all night. He's gone.",
            "mild_failure": "The small print keeps moving. You get a headache and sign nothing.",
            "failure": "You read until dawn. It's just the word 'mine' over and over.",
            "critical_failure": "You read it so closely you fall into it. You spend a day lost in the paragraphs.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
        {
            "label": "Counter-offer: he does the chores",
            "description": "If he's staying, he's pulling his weight.",
            "critical_success": "Pib agrees, and turns out to be an amazing cleaner. The house sparkles. He's still a menace, but a tidy one.",
            "success": "Pib grudgingly does the hoovering. He hoovers the curtains clean off the rail, but he does it.",
            "mild_success": "He does the dishes. With fire. They're clean, technically.",
            "mild_failure": "He 'tidies' everything into one enormous pile.",
            "failure": "He does the laundry. Everything is now pink, including the toaster.",
            "critical_failure": "He 'cleans' the bathroom by summoning a smaller demon to do it. Now there are two of them, briefly.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Rip up the contract",
            "description": "No deals. Not today, not ever.",
            "critical_success": "You rip it up and Pib gasps. 'Nobody's ever said no before.' He respects you now, from a distance. He's gone.",
            "success": "The contract tears with a shriek. Pib is so offended he moves out on the spot.",
            "mild_success": "It takes three goes to rip, but you do it. Pib storms off in a huff, for good.",
            "mild_failure": "The contract won't rip. It's made of something worse than paper.",
            "failure": "The pieces glue themselves back together and Pib laughs for an hour.",
            "critical_failure": "The contract bites you. Pib laughs so hard he falls off the bed.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S", "stress": 15},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
    ],
}
