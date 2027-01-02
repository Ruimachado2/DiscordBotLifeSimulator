# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_badger_cousins [family_chaos/badger_cousins.py]: embrace_your_badger_side on a win (in 5 to 14 days)
# --- End of story links ---

# Twelve Per Cent Badger

EVENT = {
    "id": "family_dna_badger",
    "once": True,
    "stages": ["young_adult", "adult"],
    "title": "Twelve Per Cent Badger",
    "description": (
        "Your family did one of those DNA tests for a laugh. The results "
        "came back: 44% British, 30% Irish, 14% Norwegian and 12% badger.\n\n"
        "Your mum isn't surprised. Your dad has gone very quiet. Your nan "
        "has started digging in the garden."
    ),
    "options": [
        {
            "label": "Enjoy being part badger",
            "key": "embrace_your_badger_side",
            "description": "Stripes. Sniffing. Staying up all night.",
            "critical_success": "You feel more yourself than ever. The local badgers welcome you as one of their own and show you where the good worms are.",
            "success": "You start sleeping in, staying up late and digging. It's very freeing.",
            "mild_success": "You buy a black and white jumper. It's a start.",
            "mild_failure": "You try digging a badger home in the garden. It floods. You've made a pond.",
            "failure": "You sniff loudly at a dinner party. Everyone sees. Nobody comments, which is worse.",
            "critical_failure": "You crawl into a real badger home to meet the family. They don't want to meet you.",
            "checks": {"happiness": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Went to meet the badger side of the family. They weren't expecting visitors",
        },
        {
            "label": "Demand a retest",
            "description": "This can't be right.",
            "critical_success": "The retest says 0% badger and 3% royalty. You're not sure which is more believable, but you'll take it.",
            "success": "The new result says 'no badger detected'. The lab apologises and sends a voucher.",
            "mild_success": "The retest says 6% badger. Halved, at least.",
            "mild_failure": "The retest says 12% badger and 2% otter. Things are getting worse.",
            "failure": "The lab's reply is just a picture of a badger and the word 'sorry'.",
            "critical_failure": "The retest says 40% badger. The lab would like you to come in. They're bringing a net.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "money_gained": {"success": "+S"},
        },
        {
            "label": "Hold a family meeting",
            "description": "Somebody knows something.",
            "critical_success": "Great-Aunt Meg finally admits she 'had a friend in the woods in 1951'. The family laughs for hours and you're closer than ever.",
            "success": "Everyone shares their weird secrets. It's oddly lovely, and very funny.",
            "mild_success": "Nobody admits anything, but the cake is nice.",
            "mild_failure": "Dad leaves halfway through to 'get some air'. He doesn't come back till morning, muddy.",
            "failure": "The meeting turns into an argument about who ate the last trifle in 1998. Nobody mentions badgers.",
            "critical_failure": "Your cousin reveals her result: 100% badger. She's been a badger all along. Nobody knows what to say.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Laugh it off",
            "description": "Everyone's a bit badger, deep down.",
            "critical_success": "Your badger jokes become the hit of every party. You get booked for a comedy night and are a huge success.",
            "success": "You laugh, the family laughs, and 'Badger' becomes your new nickname. You don't mind it.",
            "mild_success": "You laugh it off, mostly. You do keep checking your hair for stripes.",
            "mild_failure": "You laugh too loudly and it comes out as a growl.",
            "failure": "Nobody else is laughing. Your nan is still digging.",
            "critical_failure": "Your joke post spreads all over the internet, and you're now known as the 'Badger Person'. Forever.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "critical_failure_sets": {"flags": ["mood_humiliated", "mood_viral"]},
        },
    ],
}
