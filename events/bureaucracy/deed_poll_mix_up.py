# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_gerald_pennyfeather_post [bureaucracy/gerald_pennyfeather_post.py]: embrace_being_gerald on a win (in 5 to 14 days)
# --- End of story links ---

# The Deed Poll Mix-Up

EVENT = {
    "id": "admin_deed_poll_mix_up",
    "title": "The Deed Poll Mix-Up",
    "description": (
        "You changed your name by deed poll, just a small tweak. The new "
        "certificate arrives, and the clerk has typed 'Gerald Pennyfeather "
        "the Third' on every line.\n\n"
        "The bank, the doctor and the dentist have already updated their "
        "records. They are very warm about it. Nobody will say why."
    ),
    "options": [
        {
            "label": "Request a correction",
            "description": "A reasonable request.",
            "critical_success": "The clerk is mortified, fixes the lot and throws in a gift voucher. You leave with your own name and a lovely biro.",
            "success": "After three forms and a stamp, you are yourself again. It takes a month.",
            "mild_success": "Most of your records are corrected. The dentist still calls you Gerald.",
            "mild_failure": "The correction form is returned, addressed to Gerald, with a stern note.",
            "failure": "The clerk corrects the name on one form and misspells it on twelve.",
            "critical_failure": "The correction triggers a new certificate, this time making you 'Gerald Pennyfeather the Fourth'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Embrace being Gerald",
            "description": "It does have a ring to it.",
            "critical_success": "Gerald is a hit. The neighbourhood throws you a welcome party, and the bank sends flowers.",
            "success": "People hold doors open for you. A man at the post office salutes. You start to enjoy it.",
            "mild_success": "You are quite happy as Gerald, though people keep asking about the Second.",
            "mild_failure": "A man arrives claiming to be Gerald the Second. He's very cross.",
            "failure": "A taxi arrives for Gerald and will not leave until paid.",
            "critical_failure": "You are asked to open a village fete as Gerald. Somebody has already printed the posters.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-XS"},
            "standing": {"critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Ask the doctor to sort it",
            "description": "They have the records.",
            "critical_success": "The doctor sorts it with a single call, and a check-up where she says you are in rude health.",
            "success": "The surgery fixes your file and offers you a boiled sweet.",
            "mild_success": "The doctor fixes some of it and hands you a leaflet about 'name wellbeing'.",
            "mild_failure": "The doctor is very sympathetic but cannot touch the form.",
            "failure": "The doctor insists you are Gerald and books you in for a Gerald-shaped check-up.",
            "critical_failure": "The doctor merges your records with another Gerald in the next village. You get a very strange letter.",
            "checks": {"health": 1, "social": 1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Do nothing and see what happens",
            "description": "It will probably blow over.",
            "critical_success": "It blows over perfectly. A week later everyone has forgotten and your original name is back like it never left.",
            "success": "Nothing happens. A bit of post comes to Gerald, and you leave it on the mat.",
            "mild_success": "The mix-up lingers and you receive a gift basket meant for a Gerald.",
            "mild_failure": "The dentist keeps calling you Gerald and you get used to it.",
            "failure": "A parcel for Gerald arrives and refuses to leave without signature.",
            "critical_failure": "You are called up for jury service, as Gerald. The summons is eleven pages long.",
            "checks": {"stress": -1},
            "effects": {"stress": "+XS", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send your accountant",
            "description": "You have one of those now.",
            "conditions": {"flags": ["fulfilled_fortune"]},
            "critical_success": "Your accountant returns with your name, an apology and a refund you weren't owed.",
            "success": "Sorted by lunch. The bill is small, considering.",
            "mild_success": "Sorted, apart from the dentist.",
            "mild_failure": "Your accountant charges by the letter, and it's a long name.",
            "failure": "Your accountant comes back as a Gerald too.",
            "critical_failure": "Your accountant files you under Gerald for tax, twice.",
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Claim for both of you",
            "description": "Two names, two of everything.",
            "conditions": {"flags": ["known_selfish"]},
            "critical_success": "Both of you get the loyalty points, the free toothbrush and a rebate.",
            "success": "Gerald does very nicely, and so do you.",
            "mild_success": "One free toothbrush. It's a start.",
            "mild_failure": "The bank asks Gerald to come in, with identification.",
            "failure": "They work it out, and take back more than you had.",
            "critical_failure": "Gerald has debts. You've just said you're Gerald.",
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
