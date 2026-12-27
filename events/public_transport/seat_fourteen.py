# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_tuba_owner [public_transport/tuba_owner.py]: take_it_home_for_safekeeping on a win (in 2 days)
# --- End of story links ---

# The Thing on Seat Fourteen

EVENT = {
    "id": "bus_seat_fourteen",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Thing on Seat Fourteen",
    "description": "Everyone has got off the number 14 except you and a tuba. It is strapped into the seat in front, very shiny, with a ticket to the end of the line.\n\nThe driver is not looking. The tuba, in some way, is.",
    "options": [
        {
            "label": "Take it home for safekeeping",
            "description": "Somebody will want it.",
            "critical_success": "You carry it home like a hero and discover you can play it beautifully. Passers-by weep and throw coins.",
            "success": "You get the tuba home without a scratch. It sits in the hall, gleaming with what looks like gratitude.",
            "mild_success": "You get it home, though not before it has bruised both your shins.",
            "mild_failure": "You get as far as the next stop before your arms give up. A stranger helps you leave it at the depot.",
            "failure": "You wedge yourself in the bus doors with it. The driver makes you leave it behind, and the whole queue watches.",
            "critical_failure": "You drop it down the bus steps. The dent is large and the depot would like you to make it good.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "bus_bandstand_tuba"}]},
                    "success": "You lift it the proper bandsman's way and get it home without a scratch.",
                    "failure": "An afternoon at the bandstand did not prepare you for bus doors. You wedge "
                    "yourself in them and have to leave it behind.",
                }
            ],
        },
        {
            "label": "Hand it to the driver",
            "description": "That is what lost property is for.",
            "critical_success": "The driver turns out to be the owner's best friend. There is a reward, and a brass fanfare at your stop.",
            "success": "The driver thanks you properly and the company sends you a voucher, which you cash in.",
            "mild_success": "The driver takes it, sighs deeply and says you're a good sort.",
            "mild_failure": "The driver says he finishes in two minutes and it's your tuba now. You argue until he takes it.",
            "failure": "The driver thinks it's yours and charges you a fare for it.",
            "critical_failure": "The driver accuses you of abandoning a tuba. There is an announcement about you for a week.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "money_gained": {
                "success": "+XS",
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-XS",
            },
        },
        {
            "label": "Give it a toot",
            "description": "One cannot hurt.",
            "critical_success": "A perfect note rings out. The bus applauds, the traffic lights turn green and you get home in four minutes.",
            "success": "It makes a noble parp. The driver smiles for the first time since spring.",
            "mild_success": "It makes a noise like a cow in a tunnel. You quite enjoy it.",
            "mild_failure": "Nothing comes out but an old sandwich crust. You feel you were not meant to know that.",
            "failure": "You blow so hard you have to lie down across two seats.",
            "critical_failure": "The note sets off every car alarm on the high street. People know it was you.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "social": "-S",
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
    ],
}
