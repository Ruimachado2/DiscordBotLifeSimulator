# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_diary_reporters [adolescence/diary_reporters.py]: write_fake_secrets_in_it on extreme failure (next day)
# --- End of story links ---

# The Diary That Talks

EVENT = {
    "id": "rebel_gossiping_diary",
    "stages": ["teen"],
    "title": "The Diary That Talks",
    "description": (
        "Your diary has started talking. Not to you, unfortunately. It has "
        "been telling your secrets to the fridge, the toaster and, last "
        "night, a neighbour's cat.\n\n"
        "This morning your mum asked, very casually, who 'the dreamy one "
        "from double chemistry' is."
    ),
    "options": [
        {
            "label": "Bribe the diary",
            "description": "A new pen. Some glitter stickers.",
            "critical_success": "The diary is won over completely. It now only gossips about other people's diaries, and it's very well informed.",
            "success": "The diary agrees to keep quiet in exchange for a gel pen and a fancy bookmark.",
            "mild_success": "It keeps most things quiet, but leaks the bit about your fear of geese.",
            "mild_failure": "It takes the stickers and then tells the washing machine everything.",
            "failure": "It wants more. It always wants more. It now owns half your stationery.",
            "critical_failure": "It reads itself aloud at the school assembly, with voices.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "money": "-XS"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Write fake secrets in it",
            "conduct": "shifty",
            "description": "Feed it lies. Rule the gossip.",
            "critical_success": "Your fake secrets spread so well that you're now rumoured to be a former child spy. People treat you with great respect.",
            "success": "Your mum now thinks you're secretly learning the harp. She's very proud.",
            "mild_success": "Some of the lies stick. A neighbour's cat is very confused about your plans to move to Peru.",
            "mild_failure": "You write that you've joined a secret society. A secret society turns up for the meeting.",
            "failure": "The diary knows they're lies and is deeply hurt. It tells everything, out of spite.",
            "critical_failure": "You write that you're secretly royalty. Somebody believes it. There are reporters on the lawn.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Bury it in the garden",
            "description": "Deep. With a big stone on top.",
            "critical_success": "Peace at last. The garden grows a lovely rose bush that smells faintly of secrets and never says a word.",
            "success": "Buried. Quiet. You start a new diary with a lock.",
            "mild_success": "Buried, but the worms seem to know an awful lot about your crush now.",
            "mild_failure": "A neighbour's dog digs it up and leaves it on the doormat for your dad to find.",
            "failure": "It's still talking under the ground. The neighbours can hear it through the fence.",
            "critical_failure": "It grows. By spring, there's a small tree in the garden reciting your Year 9 poetry.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            # The little tree that recites Year 9 poetry joins the cast.
            "critical_failure_sets": {"cast": {"tree": "+2"}},
        },
        {
            "label": "Own it",
            "description": "Tell everyone your secrets yourself. Beat it to the punch.",
            "critical_success": "Your honesty is so disarming that people start telling you their secrets. You become the school's wisest listener.",
            "success": "Everyone knows now, and it's fine, honestly. The dreamy one from double chemistry smiles at you.",
            "mild_success": "It's awkward for a week, then everyone gets bored and moves on.",
            "mild_failure": "You overshare. People now know things about your feet that they cannot forget.",
            "failure": "The diary sulks because you stole its thunder, and makes up worse ones.",
            "critical_failure": "You confess everything over the school tannoy. The dreamy one from double chemistry changes schools.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
