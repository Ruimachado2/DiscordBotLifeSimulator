"""
The War of the Wheelie Bins (events/hedge_war/): what each battle and
weapon is worth, for the odds of winning the street at the summit.
"""

# The card where the street is won or lost, and the options that claim it.
WAR_SUMMIT_CARD = "battle_summit"
WAR_SUMMIT_CLAIMS = (
    "claim_the_street",
    "hand_back_the_golden_tape_measure",
    "call_your_witness_from_number_3",
    "let_doreen_propose_you",
)

# The battles that go in the war record, and how much each one counts.
WAR_BATTLES = {
    "battle_dawn_raid": 1,
    "battle_gnome_night": 1,
    "battle_leak": 1,
    "battle_counter_attack": 1,
    "battle_siege": 1,
    "battle_great_battle": 2,
}

# The weapons from battle_arsenal (flag: what a poll calls it). Turning up
# armed counts for this much in the record, empty-handed against.
WAR_WEAPONS = {
    "battle_hose": "Your hose battery",
    "battle_armour": "Your armour",
    "battle_scones": "Your scones",
    "battle_catapult": "Your catapult",
}
WAR_ARMED_SCORE = 1

# Where a weapon helps the roll: (card, option key) to the weapons that do.
# Each card has other words for these ("text_variants"), so keep them in step.
WAR_WEAPON_HELPS = {
    ("battle_dawn_raid", "take_the_golden_tape_measure"): ("battle_armour",),
    ("battle_dawn_raid", "soak_the_war_map"): ("battle_hose",),
    ("battle_gnome_night", "charge_out_in_your_pyjamas"): ("battle_armour",),
    ("battle_leak", "offer_the_spy_a_better_deal"): ("battle_scones",),
    ("battle_counter_attack", "hold_the_gate"): ("battle_armour",),
    ("battle_counter_attack", "open_fire_from_the_window"): (
        "battle_catapult",
        "battle_scones",
        "battle_hose",
    ),
    ("battle_great_battle", "lead_the_charge"): ("battle_armour",),
    ("battle_great_battle", "command_from_the_upstairs_window"): ("battle_catapult",),
}
WAR_WEAPON_BONUS = 1

# At the summit: this many points of war record make +1 (or -1), at most so much.
WAR_SCORE_PER_ROLL_POINT = 2
WAR_BONUS_MAX = 3
